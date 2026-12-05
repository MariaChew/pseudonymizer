import ast
import evaluate
from datasets import load_dataset
from transformers import (
    AutoTokenizer,
    AutoModelForTokenClassification,
    DataCollatorForTokenClassification,
    Trainer,
    TrainingArguments,
)


class ModelEvaluator:
    def __init__(self, model_name: str, dataset_name: str):
        self.model_name = model_name
        self.dataset_name = dataset_name
        
        print(f"Загрузка модели и токенизатора: {model_name}...")
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForTokenClassification.from_pretrained(model_name)
        
        # Получаем список классов из самой модели
        self.label_list = [self.model.config.id2label[i] for i in range(len(self.model.config.id2label))]
        self.label2id = self.model.config.label2id

    @staticmethod
    def _parse_list_str(s):
        """
        Безопасно превращает строку в список. 
        Нужно, так как CSV датасеты иногда грузятся как строки "['Ivan', 'Petrov']".
        """
        if isinstance(s, list):
            return s
        if isinstance(s, str):
            try:
                parsed = ast.literal_eval(s)
                if isinstance(parsed, list):
                    return parsed
                return [parsed]
            except (ValueError, SyntaxError):
                return s.split()
        return [s]

    def _tokenize_and_align(self, examples):
        """Токенизация с выравниванием меток (BIO)."""
        tokens_batch = [self._parse_list_str(t) for t in examples["tokens"]]
        tokenized = self.tokenizer(tokens_batch, truncation=True, is_split_into_words=True)
        
        labels = []
        for i, label_seq in enumerate(examples["ner_tags"]):
            label = self._parse_list_str(label_seq)
            word_ids = tokenized.word_ids(batch_index=i)
            prev = None
            label_ids = []
            for wid in word_ids:
                if wid is None:
                    label_ids.append(-100)
                elif wid != prev:
                    tag_str = str(label[wid]) if wid < len(label) else "O"
                    label_ids.append(self.label2id.get(tag_str, self.label2id.get("O", 0)))
                else:
                    label_ids.append(-100)
                prev = wid
            labels.append(label_ids)
        tokenized["labels"] = labels
        return tokenized

    def _compute_metrics(self, eval_pred):
        """Подсчет метрик NER через библиотеку evaluate (seqeval)."""
        predictions, labels = eval_pred
        predictions = predictions.argmax(axis=-1)
        
        true_predictions = [
            [self.label_list[p] for p, l in zip(prediction, label) if l != -100]
            for prediction, label in zip(predictions, labels)
        ]
        true_labels = [
            [self.label_list[l] for p, l in zip(prediction, label) if l != -100]
            for prediction, label in zip(predictions, labels)
        ]
        
        metric = evaluate.load("seqeval")
        return metric.compute(predictions=true_predictions, references=true_labels)

    def run(self):
        """Запуск полного пайплайна оценки."""
        print(f"Загрузка датасета: {self.dataset_name}...")
        dataset = load_dataset(self.dataset_name)
        
        # Определяем сплит (в бенчмарке он может называться test или train)
        eval_split = "test" if "test" in dataset else "train"
        test_dataset = dataset[eval_split]

        print("Предобработка тестовых данных...")
        test_dataset = test_dataset.map(self._tokenize_and_align, batched=True)

        print("Запуск инференса и подсчета метрик...")
        # Используем Trainer просто как удобную обертку для батчевого инференса
        args = TrainingArguments(
            output_dir="./eval_results",
            per_device_eval_batch_size=16,
            report_to="none"  # Отключаем интеграции с wandb/mlflow для консольного вывода
        )

        trainer = Trainer(
            model=self.model,
            args=args,
            eval_dataset=test_dataset,
            data_collator=DataCollatorForTokenClassification(self.tokenizer),
            compute_metrics=self._compute_metrics,
        )

        results = trainer.evaluate()
        
        print("\n" + "="*40)
        print("РЕЗУЛЬТАТЫ ОЦЕНКИ МОДЕЛИ")
        print("="*40)
        for key, value in results.items():
            if key.startswith("eval_"):
                # Красиво форматируем вывод
                metric_name = key.replace("eval_", "").capitalize()
                print(f"{metric_name:>20}: {value:.4f}")


if __name__ == "__main__":
    # Указываем модель с HuggingFace и тестовый датасет
    evaluator = ModelEvaluator(
        model_name="redmadrobot-rnd/rubert-base-pii-ner",
        dataset_name="redmadrobot-rnd/pii_benchmark"
    )
    evaluator.run()

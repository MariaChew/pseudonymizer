import ast
import evaluate
from datasets import load_dataset
from transformers import (
    AutoTokenizer,
    AutoModelForTokenClassification,
    TrainingArguments,
    Trainer,
    DataCollatorForTokenClassification,
)

MODEL_NAME = "cointegrated/rubert-tiny2"
TRAIN_DS = "redmadrobot-rnd/pii_train"
TEST_DS = "redmadrobot-rnd/pii_benchmark"

print("Загрузка датасетов...")
dataset = load_dataset(TRAIN_DS)
test_dataset = load_dataset(TEST_DS)

# Вспомогательная функция: безопасно превращает строку в список
# (CSV файлы часто грузятся как строки, например "['O', 'B-PER']" или "O B-PER")
def parse_list_str(s):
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

# --- ИСПРАВЛЕНИЕ ОШИБКИ ---
# Собираем уникальные теги, проходясь по данным, а не через .features
all_tags = set()
for tags in dataset["train"]["ner_tags"]:
    all_tags.update([str(t) for t in parse_list_str(tags)])

label_list = sorted(list(all_tags))
id2label = {i: label for i, label in enumerate(label_list)}
label2id = {label: i for i, label in enumerate(label_list)}
print(f"Найдено классов: {len(label_list)}")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

def tokenize_and_align(examples):
    # Принудительно делаем из токенов список строк
    tokens_batch = [parse_list_str(t) for t in examples["tokens"]]
    
    tokenized = tokenizer(
        tokens_batch, truncation=True, is_split_into_words=True
    )
    
    labels = []
    for i, label_seq in enumerate(examples["ner_tags"]):
        label = parse_list_str(label_seq)
        word_ids = tokenized.word_ids(batch_index=i)
        prev = None
        label_ids = []
        for wid in word_ids:
            if wid is None:
                label_ids.append(-100)
            elif wid != prev:
                # Берем тег по индексу и переводим в числовой ID через маппинг
                tag_str = str(label[wid]) if wid < len(label) else "O"
                label_ids.append(label2id.get(tag_str, label2id.get("O", 0)))
            else:
                label_ids.append(-100)
            prev = wid
        labels.append(label_ids)
    tokenized["labels"] = labels
    return tokenized

print("Токенизация данных (это может занять пару минут)...")
dataset = dataset.map(tokenize_and_align, batched=True)
test_dataset = test_dataset.map(tokenize_and_align, batched=True)

model = AutoModelForTokenClassification.from_pretrained(
    MODEL_NAME,
    num_labels=len(label_list),
    id2label=id2label,
    label2id=label2id,
)

metric = evaluate.load("seqeval")

def compute_metrics(eval_pred):
    predictions, labels = eval_pred
    predictions = predictions.argmax(axis=-1)
    true_predictions = [
        [label_list[p] for p, l in zip(prediction, label) if l != -100]
        for prediction, label in zip(predictions, labels)
    ]
    true_labels = [
        [label_list[l] for p, l in zip(prediction, label) if l != -100]
        for prediction, label in zip(predictions, labels)
    ]
    return metric.compute(predictions=true_predictions, references=true_labels)

args = TrainingArguments(
    output_dir="./model",
    learning_rate=2e-5,
    per_device_train_batch_size=16,
    num_train_epochs=3,
    evaluation_strategy="epoch",
    save_strategy="epoch",
    load_best_model_at_end=True,
)

# Проверяем, как называется тестовый сплит (иногда это 'test', иногда 'train' для бенчмарков)
eval_split = "test" if "test" in test_dataset else "train"

trainer = Trainer(
    model=model,
    args=args,
    train_dataset=dataset["train"],
    eval_dataset=test_dataset[eval_split],
    data_collator=DataCollatorForTokenClassification(tokenizer),
    compute_metrics=compute_metrics,
)

print("Начало обучения...")
trainer.train()
trainer.save_model("./model")
tokenizer.save_pretrained("./model")
print("Обучение завершено! Модель сохранена в папку ./model")
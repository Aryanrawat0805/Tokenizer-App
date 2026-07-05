from tokenizers import Tokenizer
from tokenizers.models import BPE
from tokenizers.pre_tokenizers import Whitespace
from tokenizers.trainers import BpeTrainer

# Create Tokenizer
tokenizer = Tokenizer(BPE())

# Split by whitespace before training
tokenizer.pre_tokenizer = Whitespace()

# Vocabulary settings
trainer = BpeTrainer(
    vocab_size=1000,
    special_tokens=["[UNK]"]
)

# Train using sample text file
tokenizer.train(
    ["sample.txt"],
    trainer
)

# Save tokenizer
tokenizer.save("tokenizer.json")

print("✅ tokenizer.json created successfully!")
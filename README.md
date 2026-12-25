# DojDo

A simple AI written in NumPy. 

# Architecture
*This architecture represents the planned project structure and may evolve during development.*
```Bash
DojDo/
├── LICENSE                         ← Project license
├── .gitignore                      ← Git exclusion rules
├── README.md                       ← Project overview and documentation
├── pyproject.toml                  ← Project metadata and dependencies
├── data/                           ←
│   ├── raw.txt                     ← Raw text training dataset
│   ├── processed/                  ← Processed training datasets
│   └── code/                       ← Code training data directory
│       ├── cpp/                    ← C++ training datasets
│       └── ...                     ← Similarly for other programming languages
├── dojdo/                          ← Main directory
│   ├── __init__.py                 ← Main package initialization
│   ├── main.py                     ← Application entry point
│   ├── config.py                   ← Application configuration
│   ├── conversation/               ← Conversation directory
│   │   ├── __init__.py             ← Conversation package initialization
│   │   ├── manager.py              ← Conversation management
│   │   ├── context.py              ← Current conversation context
│   │   └── history.py              ← Conversation history management
│   ├── memory/                     ← Memory directory
│   │   ├── __init__.py             ← Memory package initialization
│   │   ├── manager.py              ← Central memory management
│   │   ├── extractor.py            ← Important information extraction
│   │   ├── importance.py           ← Memory importance evaluation
│   │   ├── retriever.py            ← Relevant memory retrieval
│   │   ├── consolidator.py         ← Duplicate merging and memory updates
│   │   └── models.py               ← Memory data structures
│   ├── database/                   ← DataBases directory
│   │   ├── __init__.py             ← Database package initialization
│   │   ├── connection.py           ← SQLite connection management
│   │   ├── schema.sql              ← Database table definitions
│   │   ├── repository.py           ← Database queries and operations
│   │   └── migrations/             ← Migrations directory
│   │       └── __init__.py         ← Database migrations package initialization
│   ├── model/                      ← Models directory
│   │   ├── __init__.py             ← Neural network package initialization
│   │   ├── model.py                ← Neural network architecture
│   │   ├── activations.py          ← Activation functions
│   │   ├── losses.py               ← Loss functions
│   │   ├── optimizers.py           ← Optimization algorithms
│   │   ├── embeddings.py           ← Token embeddings
│   │   └── sampling.py             ← Text generation sampling
│   ├── tokenizer/                  ← Tokenizer directory
│   │   ├── __init__.py             ← Tokenizer package initialization
│   │   ├── tokenizer.py            ← Text tokenization
│   │   └── vocabulary.py           ← Vocabulary management
│   ├── code_generation/            ← Code generator directory
│   │   ├── __init__.py             ← Code generation package initialization
│   │   ├── generator.py            ← Source code generation
│   │   └── languages/              ← Programming languages
│   │       ├── __init__.py         ← Programming languages package initialization
│   │       ├── cpp.py              ← C++ language support
│   │       └── ...                 ← Similarly for other programming languages
│   ├── training/                   ← Training directory
│   │   ├── __init__.py             ← Training package initialization
│   │   ├── training.py             ← Model training loop
│   │   └── evaluation.py           ← Model evaluation
│   └── utils/                      ← Utilities
│       ├── __init__.py             ← Utilities package initialization
│       └── visualization.py        ← Training metrics visualization
├── notebooks/                      ← Jupites notebooks
│   ├── 01_data_exploration.ipynb   ← Dataset exploration
│   ├── 02_activations.ipynb        ← Activation function experiments
│   ├── 03_forward_pass.ipynb       ← Forward pass experiments
│   ├── 04_backpropagation.ipynb    ← Backpropagation experiments
│   └── 05_training.ipynb           ← Training experiments
├── tests/                          ← Tests directory
│   ├── test_model.py               ← Neural network tests
│   ├── test_tokenizer.py           ← Tokenizer tests
│   ├── test_training.py            ← Training tests
│   ├── test_memory.py              ← Memory system tests
│   ├── test_database.py            ← Database tests
│   └── test_code_generation.py     ← Code generation tests
└── docs/                           ← Documentations
    ├── architecture.md             ← System architecture documentation
    ├── memory.md                   ← Long-term memory documentation
    ├── model.md                    ← Neural network documentation
    └── training.md                 ← Training process documentation
```
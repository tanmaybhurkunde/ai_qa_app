
evaluation_dataset = [
    {
        "question": "How does Kafka distribute data across brokers?",
        "expected_contexts": [
            "Topics are divided into partitions"
        ],
        "expected_answer": "Kafka distributes data across brokers by dividing topics into partitions."
    },
    {
        "question": "How do producers and consumers work in Kafka?",
        "expected_contexts": [
            "Kafka uses producers to publish messages",
            "consumers to read messages from topics"
        ],
        "expected_answer": "Producers publish messages to Kafka topics, and consumers read messages from those topics."
    },
    {
        "question": "What is Apache Kafka?",
        "expected_contexts": [
            "Apache Kafka is a distributed event streaming platform"
        ],
        "expected_answer": "Apache Kafka is a distributed event streaming platform."
    },
    {
        "question": "What is machine learning?",
        "expected_contexts": [],
        "expected_answer": None
    }
]

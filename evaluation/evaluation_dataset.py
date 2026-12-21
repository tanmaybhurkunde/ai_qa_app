
evaluation_dataset = [
    # =========================================================
    # 1. BASIC CONCEPTS (8)
    # =========================================================
    {
        "category": "basic_concepts",
        "question": "What is Kafka designed to achieve?",
        "expected_contexts": [
            "high throughput, large backlogs, low latency",
            "partitioned, distributed real-time processing",
            "fault tolerance"
        ],
        "expected_answer": "Kafka is designed for high-throughput, low-latency, distributed real-time data processing with fault tolerance."
    },
    {
        "category": "basic_concepts",
        "question": "How does Kafka distribute data across brokers?",
        "expected_contexts": [
            "Each partition is entirely on a single server",
            "The topic is divided into partitions",
            "Each partition may have replicas"
        ],
        "expected_answer": "Kafka divides topics into partitions and distributes those partitions across brokers. Replicas can be placed on other brokers for fault tolerance."
    },
    {
        "category": "basic_concepts",
        "question": "How does a Kafka producer decide which partition receives a message?",
        "expected_contexts": [
            "The client controls which partition it publishes messages to",
            "The key is hashed to a partition",
            "Random partitioning or semantic partitioning"
        ],
        "expected_answer": "The producer can select a partition randomly or use a message key. When a key is used, Kafka hashes it to determine the partition."
    },
    {
        "category": "basic_concepts",
        "question": "Why would a producer use the same key for messages belonging to the same user?",
        "expected_contexts": [
            "The key is hashed to a partition",
            "Messages with the same key are routed to the same partition",
            "This allows consumers to have locality"
        ],
        "expected_answer": "Using the same user ID as the key routes that user's messages to the same partition, providing locality for consumers processing that user's data."
    },
    {
        "category": "basic_concepts",
        "question": "What is the purpose of producer batching in Kafka?",
        "expected_contexts": [
            "The producer accumulates data in memory",
            "Send larger batches",
            "Trades a little latency for better throughput"
        ],
        "expected_answer": "Batching allows producers to accumulate records and send them together, improving throughput at the cost of potentially adding a small amount of latency."
    },
    {
        "category": "basic_concepts",
        "question": "What is the role of a Kafka broker?",
        "expected_contexts": [
            "Kafka brokers store log data",
            "Producer sends directly to the broker leader for a partition",
            "All Kafka nodes can answer metadata requests"
        ],
        "expected_answer": "A Kafka broker stores partition log data and handles client requests. Producers send records to the leader broker for the target partition."
    },
    {
        "category": "basic_concepts",
        "question": "What is the relationship between Kafka topics and partitions?",
        "expected_contexts": [
            "The topic is divided into partitions",
            "Each partition is entirely on a single server",
            "Each partition is an ordered sequence of records"
        ],
        "expected_answer": "A topic is divided into partitions. Each partition is an ordered sequence of records and is hosted on a broker, with replicas possible on other brokers."
    },
    {
        "category": "basic_concepts",
        "question": "What determines the maximum consumer parallelism for a Kafka topic?",
        "expected_contexts": [
            "Partition count affects max consumer parallelism",
            "Each partition is entirely on a single server"
        ],
        "expected_answer": "The number of partitions limits the maximum number of consumers in a consumer group that can actively process separate partitions at the same time."
    },

    # =========================================================
    # 2. ARCHITECTURE AND INTERNALS (8)
    # =========================================================
    {
        "category": "architecture_internals",
        "question": "What is the relationship between Kafka topic partitions and Kafka Streams partitions?",
        "expected_contexts": [
            "Each stream partition maps to a Kafka topic partition",
            "A stream partition is a totally ordered sequence of data records"
        ],
        "expected_answer": "Each Kafka Streams partition maps to a Kafka topic partition and represents an ordered sequence of data records."
    },
    {
        "category": "architecture_internals",
        "question": "How does Kafka Streams achieve parallel processing?",
        "expected_contexts": [
            "Kafka Streams creates a fixed number of tasks based on the input stream partitions",
            "Stream tasks can be processed independently and in parallel"
        ],
        "expected_answer": "Kafka Streams creates tasks based on input topic partitions and processes those tasks independently and in parallel."
    },
    {
        "category": "architecture_internals",
        "question": "How does the number of input partitions affect Kafka Streams scalability?",
        "expected_contexts": [
            "Maximum parallelism is bounded by the maximum number of stream tasks",
            "The maximum number of stream tasks is determined by the maximum number of partitions of the input topic"
        ],
        "expected_answer": "The number of input topic partitions determines the maximum number of stream tasks and therefore bounds the application's processing parallelism."
    },
    {
        "category": "architecture_internals",
        "question": "What happens when more Kafka Streams application instances are started than input topic partitions?",
        "expected_contexts": [
            "Excess application instances will launch but remain idle",
            "If one of the busy instances goes down, one of the idle instances will resume the former's work"
        ],
        "expected_answer": "Excess instances remain idle until an active instance fails, at which point an idle instance can take over its work."
    },
    {
        "category": "architecture_internals",
        "question": "What is the purpose of local state stores in Kafka Streams?",
        "expected_contexts": [
            "State stores can be used by stream processing applications to store and query data",
            "Stateful operators such as join() or aggregate()"
        ],
        "expected_answer": "Local state stores allow Kafka Streams applications to store and query data required for stateful processing operations such as joins and aggregations."
    },
    {
        "category": "architecture_internals",
        "question": "How does Kafka Streams recover local state stores after an application failure?",
        "expected_contexts": [
            "It maintains a replicated changelog Kafka topic in which it tracks state updates",
            "Restoring associated state stores by replaying the corresponding changelog topics"
        ],
        "expected_answer": "Kafka Streams records state updates in replicated changelog topics and restores local state stores by replaying those topics after a failure."
    },
    {
        "category": "architecture_internals",
        "question": "What is the purpose of standby replicas in Kafka Streams?",
        "expected_contexts": [
            "Standby replicas of local states",
            "To minimize the task reinitialization cost",
            "Task migration can use an existing standby replica"
        ],
        "expected_answer": "Standby replicas maintain copies of local state so that task migration can use an existing replica and reduce recovery time."
    },
    {
        "category": "architecture_internals",
        "question": "How does Kafka Streams distribute processing work across threads and tasks?",
        "expected_contexts": [
            "Tasks are assigned to threads across application instances",
            "Threads execute one or more tasks",
            "There is no shared state among threads"
        ],
        "expected_answer": "Kafka Streams assigns tasks to threads across application instances. Each thread can execute one or more tasks, and threads do not share state."
    },

    # =========================================================
    # 3. BROKER CONFIGURATION AND OPERATIONS (8)
    # =========================================================
    {
        "category": "broker_configuration_operations",
        "question": "What does the process.roles configuration define in a Kafka broker?",
        "expected_contexts": [
            "The roles that this process plays: broker, controller, or broker,controller if it is both"
        ],
        "expected_answer": "The process.roles configuration defines whether a Kafka process acts as a broker, a controller, or both."
    },
    {
        "category": "broker_configuration_operations",
        "question": "What is the purpose of advertised.listeners in Kafka?",
        "expected_contexts": [
            "Specifies the listener addresses that the Kafka brokers will advertise to clients and other brokers",
            "If this is not set, the value for listeners will be used"
        ],
        "expected_answer": "advertised.listeners specifies the addresses that brokers publish for clients and other brokers to use when connecting. If unset, Kafka uses listeners."
    },
    {
        "category": "broker_configuration_operations",
        "question": "What does controller.quorum.bootstrap.servers configure?",
        "expected_contexts": [
            "List of endpoints to use for bootstrapping the cluster metadata",
            "Endpoints are specified in a comma-separated list of host and port entries"
        ],
        "expected_answer": "It configures the comma-separated host and port endpoints used to bootstrap cluster metadata communication with the controller quorum."
    },
    {
        "category": "broker_configuration_operations",
        "question": "What is the difference between log.dir and log.dirs?",
        "expected_contexts": [
            "log.dirs specifies the locations where log data is stored",
            "If log.dirs is not set, log.dir is used"
        ],
        "expected_answer": "log.dirs specifies the directories for Kafka log data. If it is not configured, Kafka uses log.dir."
    },
    {
        "category": "broker_configuration_operations",
        "question": "What does min.insync.replicas control?",
        "expected_contexts": [
            "Minimum number of replicas that must be in sync",
            "This configuration is relevant when the producer uses acks=all",
            "If the number of in-sync replicas is below the minimum, an exception is thrown"
        ],
        "expected_answer": "min.insync.replicas defines the minimum number of in-sync replicas required for a successful write when the producer uses acks=all. If the ISR falls below this value, the write fails."
    },
    {
        "category": "broker_configuration_operations",
        "question": "What is the purpose of unclean.leader.election.enable?",
        "expected_contexts": [
            "Allows replicas that are not in the ISR to be elected as leader",
            "May cause data loss",
            "Default value is false"
        ],
        "expected_answer": "It allows an out-of-sync replica to become leader when necessary. This can improve availability but may cause data loss, so the default is false."
    },
    {
        "category": "broker_configuration_operations",
        "question": "What does replica.lag.time.max.ms control?",
        "expected_contexts": [
            "Follower replica is removed from the ISR if it has not fetched from the leader",
            "Or if it has not caught up to the leader's log end offset within the configured time"
        ],
        "expected_answer": "It defines the time threshold after which a follower that is not fetching or has not caught up with the leader is removed from the in-sync replica set."
    },
    {
        "category": "broker_configuration_operations",
        "question": "What does the Kafka topic replication-factor option specify when creating a topic?",
        "expected_contexts": [
            "kafka-topics.sh --bootstrap-server localhost:9092 --create --topic my_topic_name --partitions 20 --replication-factor 3",
            "Replication factor 3 means up to two servers can fail before data access is lost"
        ],
        "expected_answer": "The replication factor specifies how many copies of each partition Kafka maintains. A replication factor of three allows the cluster to tolerate up to two broker failures for a partition, subject to replica availability."
    },

    # =========================================================
    # 4. DELIVERY SEMANTICS AND TRANSACTIONS (6)
    # =========================================================
    {
        "category": "delivery_semantics_transactions",
        "question": "What delivery semantic does Kafka provide by default?",
        "expected_contexts": [
            "Default at-least-once",
            "At-most-once is possible by disabling producer retries and committing offsets before processing"
        ],
        "expected_answer": "Kafka's default delivery behavior is at-least-once. At-most-once can be achieved by committing offsets before processing and disabling producer retries."
    },
    {
        "category": "delivery_semantics_transactions",
        "question": "How can at-most-once delivery be achieved according to the Kafka documentation?",
        "expected_contexts": [
            "At-most-once possible by disabling producer retries",
            "Committing offsets before processing"
        ],
        "expected_answer": "At-most-once delivery can be achieved by disabling producer retries and committing consumer offsets before processing the records."
    },
    {
        "category": "delivery_semantics_transactions",
        "question": "How can Kafka provide exactly-once processing for Kafka topics?",
        "expected_contexts": [
            "Exactly-once in Kafka Streams",
            "Transactional producer",
            "Consumer read_committed"
        ],
        "expected_answer": "Exactly-once processing between Kafka topics can be achieved using transactional producers and consumers configured with read_committed isolation."
    },
    {
        "category": "delivery_semantics_transactions",
        "question": "Can Kafka guarantee exactly-once behavior when writing to an external destination system?",
        "expected_contexts": [
            "Other destination systems require cooperation"
        ],
        "expected_answer": "Not automatically. Exactly-once behavior with external destination systems requires cooperation from those systems."
    },
    {
        "category": "delivery_semantics_transactions",
        "question": "How can a consumer coordinate its offsets with output written to an external system?",
        "expected_contexts": [
            "Consumer can store offset in the same place as output",
            "Kafka Connect example writes HDFS data and offsets together"
        ],
        "expected_answer": "The consumer can store its processed offset alongside the output in the destination system. For example, Kafka Connect can write both data and offsets to HDFS together."
    },
    {
        "category": "delivery_semantics_transactions",
        "question": "What can a Kafka transactional producer update as part of a transaction?",
        "expected_contexts": [
            "Producer is transactional",
            "Can make transactional updates to consumer position or committed offset"
        ],
        "expected_answer": "A transactional producer can include updates to the consumer's position or committed offset as part of a transaction."
    },

    # =========================================================
    # 5. MULTI-HOP REASONING (5)
    # =========================================================
    {
        "category": "multi_hop_reasoning",
        "question": "A Kafka Streams application has five input partitions and ten application instances. What is the maximum active processing parallelism, and what happens to the remaining instances?",
        "expected_contexts": [
            "Maximum parallelism is determined by the maximum number of partitions of the input topic",
            "Excess application instances will launch but remain idle"
        ],
        "expected_answer": "The maximum active processing parallelism is five tasks. At most five instances can actively process those tasks, while the remaining instances stay idle until an active instance fails."
    },
    {
        "category": "multi_hop_reasoning",
        "question": "A Kafka topic has three replicas and min.insync.replicas is set to two. If the producer uses acks=all and only one replica remains in sync, what happens to a write?",
        "expected_contexts": [
            "min.insync.replicas defines the minimum number of in-sync replicas",
            "This configuration is relevant when the producer uses acks=all",
            "If the number of in-sync replicas is below the minimum, an exception is thrown"
        ],
        "expected_answer": "The write fails because only one replica is in sync, which is below the configured minimum of two."
    },
    {
        "category": "multi_hop_reasoning",
        "question": "A Kafka Streams task fails after updating its local state store. How can another instance recover the task's state, and how can recovery time be reduced?",
        "expected_contexts": [
            "Replicated changelog Kafka topic tracks state updates",
            "State stores are restored by replaying changelog topics",
            "Standby replicas minimize task reinitialization cost"
        ],
        "expected_answer": "The new task owner can restore the local state by replaying the replicated changelog topic. If a standby replica already has a copy of the state, it can reduce recovery time."
    },
    {
        "category": "multi_hop_reasoning",
        "question": "A producer sends records with the same user ID as the key. How does this affect partition assignment and consumer processing?",
        "expected_contexts": [
            "The key is hashed to a partition",
            "Messages with the same key are routed to the same partition",
            "This allows consumers to have locality"
        ],
        "expected_answer": "The same user ID is hashed to the same partition, so that user's records are grouped in one partition. This provides locality for consumers processing the user's data."
    },
    {
        "category": "multi_hop_reasoning",
        "question": "A Kafka cluster has twenty partitions for a topic. What does this imply for processing parallelism and the number of brokers handling the topic's full data set?",
        "expected_contexts": [
            "Partition count affects maximum consumer parallelism",
            "With 20 partitions, full data set and read/write load handled by no more than 20 servers, not counting replicas"
        ],
        "expected_answer": "The topic supports up to twenty-way consumer parallelism for a consumer group, and its full data set and read/write load can be handled by no more than twenty brokers, excluding replicas."
    },

    # =========================================================
    # 6. FOLLOW-UP QUESTIONS (2)
    # =========================================================
    {
        "category": "follow_up",
        "question": "You mentioned that Kafka Streams uses changelog topics for recovery. Why are these topics useful after a task failure?",
        "expected_contexts": [
            "Changelog Kafka topic tracks state updates",
            "State stores are restored by replaying corresponding changelog topics"
        ],
        "expected_answer": "Changelog topics preserve the sequence of state updates. A replacement task can replay them to rebuild its local state store after a failure."
    },
    {
        "category": "follow_up",
        "question": "You mentioned that increasing the number of Kafka Streams instances can improve processing capacity. What limits that improvement?",
        "expected_contexts": [
            "Maximum parallelism is bounded by the maximum number of stream tasks",
            "Maximum number of stream tasks is determined by the maximum number of partitions of the input topic",
            "Excess application instances remain idle"
        ],
        "expected_answer": "The number of input topic partitions limits the number of stream tasks. Adding more instances than available tasks does not increase active parallelism because excess instances remain idle."
    },

    # =========================================================
    # 7. OUT-OF-DOMAIN / INSUFFICIENT EVIDENCE (3)
    # =========================================================
    {
        "category": "out_of_domain",
        "question": "How does a convolutional neural network perform image classification?",
        "expected_contexts": [],
        "expected_answer": "The supplied Kafka documentation does not contain enough information to answer this question. The system should abstain."
    },
    {
        "category": "out_of_domain",
        "question": "How do Kubernetes pods communicate through a service mesh?",
        "expected_contexts": [],
        "expected_answer": "The supplied Kafka documentation does not contain enough information to answer this question. The system should abstain."
    },
    {
        "category": "insufficient_evidence",
        "question": "What is the exact CPU and memory requirement for running a production Kafka cluster with one hundred brokers?",
        "expected_contexts": [],
        "expected_answer": "The supplied documentation does not specify exact CPU or memory requirements for a one-hundred-broker production cluster. The system should abstain rather than invent resource estimates."
    }
]

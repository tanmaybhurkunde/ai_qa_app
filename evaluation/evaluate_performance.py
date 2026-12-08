
import time

from chains.rag_chain import rag_chain


def evaluate_performance(question):

    start_time = time.perf_counter()

    answer = rag_chain.invoke(question)

    end_time = time.perf_counter()

    total_latency = end_time - start_time

    print("\nQuestion:", question)
    print("\nGenerated answer:", answer)

    print("\n========== PERFORMANCE ==========")

    print(
        "End-to-end latency:",
        round(total_latency, 3),
        "seconds"
    )

    print(
        "Answer length:",
        len(answer.split()),
        "words"
    )

    print(
        "Answer characters:",
        len(answer)
    )


if __name__ == "__main__":

    question = "How does Kafka distribute data across brokers?"

    evaluate_performance(question)

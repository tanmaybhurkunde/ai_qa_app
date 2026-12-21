
import asyncio
from openai import AsyncOpenAI

from ragas.llms import llm_factory
# from ragas.embeddings import LangchainEmbeddingsWrapper
from ragas.metrics.collections import (
    Faithfulness,
    # AnswerRelevancy,
    ContextPrecision,
    ContextRecall
)

from chains.rag_chain import rag_chain
from services.hybrid_retriever import get_hybrid_results
# from services.embedding_service import get_embeddings
from evaluation.evaluation_dataset import evaluation_dataset


# 1. Configure evaluation LLM
client = AsyncOpenAI(
    api_key="ollama",
    base_url="http://localhost:11434/v1",
    timeout=180
)

evaluator_llm = llm_factory(
    "qwen3:4b-instruct",
    provider="openai",
    client=client
)


# 2. Configure evaluation embeddings
# evaluator_embeddings = LangchainEmbeddingsWrapper(
#     get_embeddings()
# )


# 3. Initialize metrics
faithfulness_metric = Faithfulness(llm=evaluator_llm)

# answer_relevancy_metric = AnswerRelevancy(
#     llm=evaluator_llm,
#     embeddings=evaluator_embeddings
# )

context_precision_metric = ContextPrecision(
    llm=evaluator_llm
)

context_recall_metric = ContextRecall(
    llm=evaluator_llm
)


# 4. Evaluate the dataset
async def evaluate_ragas():

    metric_totals = {
        "faithfulness": 0,
        # "answer_relevancy": 0,
        "context_precision": 0,
        "context_recall": 0
    }

    evaluated_count = 0
    negative_queries = 0
    correct_abstentions = 0

    for item in evaluation_dataset:

        question = item["question"]
        reference = item["expected_answer"]

        print("\n" + "=" * 60)
        print("Question:", question, flush=True)

        # Retrieve documents
        print("Retrieving documents...", flush=True)

        results = get_hybrid_results(question)

        contexts = [
            document.page_content
            for document, score in results
        ]

        # Handle negative queries separately
        if reference is None:

            negative_queries += 1

            answer = rag_chain.invoke(question)

            print("Generated answer:", answer)

            abstained = (
                "don't have enough information"
                in answer.lower()
            )

            if abstained:
                correct_abstentions += 1
                print("Abstention: Correct")
            else:
                print("Abstention: Incorrect")

            continue

        # Generate answer
        print("Generating answer...", flush=True)

        answer = rag_chain.invoke(question)

        print("Generated answer:", answer)

        # Evaluate all four metrics sequentially
        print("Evaluating Faithfulness...", flush=True)

        faithfulness = await faithfulness_metric.ascore(
            user_input=question,
            response=answer,
            retrieved_contexts=contexts
        )

        print("Evaluating Answer Relevancy...", flush=True)

        # relevancy = await answer_relevancy_metric.ascore(
        #     user_input=question,
        #     response=answer
        # )

        print("Evaluating Context Precision...", flush=True)

        precision = await context_precision_metric.ascore(
            user_input=question,
            reference=reference,
            retrieved_contexts=contexts
        )

        print("Evaluating Context Recall...", flush=True)

        recall = await context_recall_metric.ascore(
            user_input=question,
            retrieved_contexts=contexts,
            reference=reference
        )

        metric_totals["faithfulness"] += faithfulness.value
        # metric_totals["answer_relevancy"] += relevancy.value
        metric_totals["context_precision"] += precision.value
        metric_totals["context_recall"] += recall.value

        evaluated_count += 1

        print("\nMetrics:")
        print("Faithfulness:", faithfulness.value)
        # print("Answer Relevancy:", relevancy.value)
        print("Context Precision:", precision.value)
        print("Context Recall:", recall.value)

    # 5. Print final averages
    print("\n" + "=" * 60)
    print("FINAL RAGAS RESULTS")
    print("=" * 60)

    if evaluated_count > 0:

        for metric, total in metric_totals.items():

            average = total / evaluated_count

            print(
                metric.replace("_", " ").title() + ":",
                round(average, 4)
            )

    print("\nNegative queries:", negative_queries)

    if negative_queries > 0:

        abstention_accuracy = (
            correct_abstentions / negative_queries
        )

        print(
            "Abstention accuracy:",
            round(abstention_accuracy, 4)
        )


if __name__ == "__main__":
    asyncio.run(evaluate_ragas())

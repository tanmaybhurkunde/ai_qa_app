
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from services.llm_service import get_llm
from chains.rag_chain import rag_chain
from evaluation.evaluation_dataset import evaluation_dataset


llm = get_llm()

correctness_prompt = ChatPromptTemplate.from_template(
    """
    Compare the generated answer with the expected answer.

    Question:
    {question}

    Expected answer:
    {expected_answer}

    Generated answer:
    {generated_answer}

    Evaluate semantic correctness.

    Return:
    Score: 0 or 1
    Explanation: Short explanation

    1 means the generated answer is factually equivalent
    to the expected answer.
    0 means it is incorrect or misses essential information.
    """
)

correctness_chain = (
    correctness_prompt
    | llm
    | StrOutputParser()
)


def evaluate_correctness():

    correct_count = 0
    evaluated_count = 0

    abstention_count = 0
    correct_abstentions = 0

    for item in evaluation_dataset:

        question = item["question"]
        expected_answer = item["expected_answer"]

        generated_answer = rag_chain.invoke(question)

        print("\nQuestion:", question)
        print("Generated answer:", generated_answer)

        # Evaluate expected abstention
        if expected_answer is None:

            evaluated_count += 1
            abstention_count += 1

            abstained = (
                "don't have enough information"
                in generated_answer.lower()
            )

            if abstained:
                correct_abstentions += 1
                print("Status: Correct abstention")
            else:
                print("Status: Incorrect abstention")

            continue

        # Evaluate answer correctness
        result = correctness_chain.invoke(
            {
                "question": question,
                "expected_answer": expected_answer,
                "generated_answer": generated_answer
            }
        )

        print("Correctness evaluation:", result)

        evaluated_count += 1

        if "Score: 1" in result:
            correct_count += 1

    print("\n========== FINAL RESULTS ==========")

    if evaluated_count > 0:
        print(
            "Answer correctness rate:",
            correct_count / (evaluated_count - abstention_count)
            if evaluated_count > abstention_count
            else 0
        )

    if abstention_count > 0:
        print(
            "Abstention accuracy:",
            correct_abstentions / abstention_count
        )


if __name__ == "__main__":
    evaluate_correctness()

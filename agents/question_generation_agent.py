class QuestionGenerationAgent:
    def run(self, product):
        questions = {
            "Informational": [
                f"What is {product['name']}?",
                f"What is the concentration of this product?",
                "What are the key ingredients?",
                "Which skin types is this product suitable for?"
            ],
            "Usage": [
                "How should this product be applied?",
                "When should this product be used?",
                "How many drops should be applied?",
                "Should it be used before sunscreen?"
            ],
            "Safety": [
                "Are there any side effects?",
                "Is this product suitable for sensitive skin?",
                "What should be done if irritation occurs?"
            ],
            "Purchase": [
                "What is the price of this product?",
                "Is this product affordable compared to similar products?",
                "What currency is the price listed in?"
            ],
            "Comparison": [
                "How does this product compare to other serums?",
                "Does it contain different ingredients than similar products?"
            ]
        }

        total = sum(len(v) for v in questions.values())
        if total < 15:
            raise ValueError("QuestionGenerationAgent: Less than 15 questions generated")

        return questions

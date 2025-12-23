import json
import os
from agents.internal_data_model_agent import InternalDataModelAgent
from agents.question_generation_agent import QuestionGenerationAgent
from agents.faq_page_agent import FAQPageAgent
from agents.product_page_agent import ProductPageAgent
from agents.comparison_page_agent import ComparisonPageAgent

class Orchestrator:
    def __init__(self, input_path):
        with open(input_path) as f:
            self.raw = json.load(f)

    def run(self):
        product = InternalDataModelAgent().run(self.raw)
        questions = QuestionGenerationAgent().run(product)
        faq = FAQPageAgent().run(product, questions)
        prod = ProductPageAgent().run(product)
        cmp = ComparisonPageAgent().run(product)
        self._write("outputs/faq.json", faq)
        self._write("outputs/product_page.json", prod)
        self._write("outputs/comparison_page.json", cmp)


    def _write(self, path, data):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)



if __name__ == "__main__":
    Orchestrator("data/input_product.json").run()

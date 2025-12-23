from templates.faq_template import faq_template

class FAQPageAgent:
    def run(self, product, questions):
        faqs = []
        for category, qs in questions.items():
            for q in qs:
                faqs.append({
                    "question": q,
                    "answer": self._answer(q, product)
                })

        if len(faqs) < 5:
            raise ValueError("FAQPageAgent: Less than 5 FAQ entries")

        return faq_template(product["name"], faqs[:5])

    def _answer(self, question, product):
        q = question.lower()
        if "price" in q:
            return product["price"]["raw"]
        if "apply" in q or "use" in q:
            return product["usage"]
        if "side effect" in q or "sensitive" in q:
            return product["safety"]
        if "ingredient" in q:
            return ", ".join(product["attributes"]["ingredients"])
        return "Based on available product information."

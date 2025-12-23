REQUIRED_FIELDS = ["product", "faqs"]
MIN_FAQS = 5

def faq_template(product_name, faqs):
    if len(faqs) < MIN_FAQS:
        raise ValueError("FAQ Template: Minimum FAQ requirement not met")

    return {
        "product": product_name,
        "faqs": faqs
    }

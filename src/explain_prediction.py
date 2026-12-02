def explain_prediction(request, prediction):
    """
    Generate employee-readable reasons for a routing prediction.
    """
    
    text = str(request.get("request_text", "")).lower()
    product = str(request.get("product_family", "")).lower()
    
    team = prediction["predicted_team"]
    confidence = prediction["confidence"]
    
    reasons = []
    
    if team == "Repairs":
        if any(word in text for word in [
            "leak", "leaking", "broken", "not working",
            "fault", "error", "noise", "stopped"
        ]):
            reasons.append(
                "The request mentions a product fault, breakdown, or malfunction."
            )
    
    elif team == "Installs & Demo":
        if any(word in text for word in [
            "install", "installation", "demo",
            "wall mount", "setup"
        ]):
            reasons.append(
                "The request appears related to installation, setup, or product demonstration."
            )
    
    elif team == "Filters & Consumables":
        if any(word in text for word in [
            "filter", "candle", "membrane", "cartridge",
            "brush", "jar", "spare"
        ]):
            reasons.append(
                "The request mentions a spare part or consumable."
            )
    
    elif team == "Billing":
        if any(word in text for word in [
            "invoice", "gst", "payment", "charged",
            "refund", "emi", "coupon", "bill"
        ]):
            reasons.append(
                "The request appears related to billing or payment."
            )
    
    elif team == "Returns & Replacement":
        if any(word in text for word in [
            "return", "replacement", "damaged",
            "wrong item", "missing item", "broken delivery"
        ]):
            reasons.append(
                "The request appears related to a return, damaged item, or replacement."
            )
    
    elif team == "Warranty Claims":
        if any(word in text for word in [
            "warranty", "guarantee", "claim",
            "coverage", "kestrel shield"
        ]):
            reasons.append(
                "The request mentions warranty coverage or a warranty claim."
            )
    
    elif team == "Product Advice":
        if any(word in text for word in [
            "recommend", "which model", "compare",
            "difference", "how to use", "suggest"
        ]):
            reasons.append(
                "The request appears to ask for product information or usage advice."
            )
    
    if product:
        reasons.append(
            f"Product family provided: {request.get('product_family')}."
        )
    
    if not reasons:
        reasons.append(
            "The team was selected using the trained model's learned patterns."
        )
    
    if confidence < 0.50:
        reasons.append(
            "Low confidence: employee review is recommended before routing."
        )
    elif confidence < 0.70:
        reasons.append(
            "Moderate confidence: verify the request before routing."
        )
    else:
        reasons.append(
            "Higher model confidence, but employee oversight is still recommended."
        )
    
    return {
        "predicted_team": team,
        "confidence": confidence,
        "reasons": reasons
    }

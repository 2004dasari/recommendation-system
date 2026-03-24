from collections import defaultdict
import heapq

ACTION_WEIGHTS = {
    "view": 1,
    "click": 2,
    "purchase": 3
}

def recommend_products(user_id, activities, products):
    
    product_score = defaultdict(int)

    # Calculate scores
    for activity in activities:
        if activity.user_id == user_id:
            weight = ACTION_WEIGHTS.get(activity.action, 1)
            product_score[activity.product_id] += weight

    # Get top 5 using heap
    top_products = heapq.nlargest(
        5,
        product_score.items(),
        key=lambda x: x[1]
    )

    # 🔥 Maintain correct order
    top_product_ids = [pid for pid, score in top_products]

    # Map id → product
    product_map = {p.id: p for p in products}

    recommended = [product_map[pid] for pid in top_product_ids if pid in product_map]

    return recommended
class ResponseStatus:
    PENDING = "pending"
    SUCCESS = "success"
    FAILED = "failed"
    
    
RESOURCES_FOR_ROLES = {
    "admin": {
        "users": ["read", "write", "delete"],
        "products": ["read", "write", "delete"],
        "orders": ["read", "write", "delete"],
        "categories": ["read", "write", "delete"],
        "delivery": ["read", "write", "delete"],
        "dashboard": ["read"]
    },
    "customer": {
        "products": ["read"],
        "orders": ["read", "write"],
        "profile": ["read", "write"],
        "cart": ["read", "write", "delete"],
        "payment": ["write"]
    },
    "seller": {
        "products": ["read", "write", "delete"],
        "orders": ["read"],
        "profile": ["read", "write"]
    },
    "delivery_manager": {
        "orders": ["read", "update"],
        "delivery": ["read", "write", "update"],
        "dashboard": ["read"]
    }
}
    
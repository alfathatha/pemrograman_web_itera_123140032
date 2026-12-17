from pyramid.view import view_config


@view_config(route_name="home", request_method="GET", renderer="json")
def home(request):
    return {
        "message": "REST API Category & Product",
        "endpoints": {
            "categories": "/api/v1/categories",
            "products": "/api/v1/products",
            "health": "/health",
        },
    }


@view_config(route_name="health", request_method="GET", renderer="json")
def health(request):
    return {"status": "ok", "version": "1.0.0"}

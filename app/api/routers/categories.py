from fastapi import APIRouter, Depends, HTTPException, status

from app.core.dependencies import get_category_service
from app.schemas.categories import Categories, Category, CategoryBase
from app.services.categories import CategoryService


router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("/")
async def read_categories(
    skip: int = 0, limit: int = 100, category_service: CategoryService = Depends(get_category_service)
) -> Categories:
    """Получить список всех категорий."""
    categories = await category_service.get_all_categories(skip=skip, limit=limit)
    return Categories(categories=[Category.model_validate(category) for category in categories])


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_category(
    category: CategoryBase, category_service: CategoryService = Depends(get_category_service)
) -> Category:
    db_category = await category_service.create_category(category=category)
    if db_category is None:
        raise HTTPException(status_code=400, detail="Category with this name  already exists")
    return Category.model_validate(db_category)


@router.get("/{category_id}")
async def read_category(
    category_id: int, category_service: CategoryService = Depends(get_category_service)
) -> Category:
    """Получить категорию по ID"""
    db_category = await category_service.get_category_by_id(category_id=category_id)
    if db_category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return Category.model_validate(db_category)

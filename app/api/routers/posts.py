from fastapi import APIRouter, Depends, HTTPException, status

from app.core.dependencies import get_post_service
from app.schemas.posts import Post, PostBase, Posts
from app.services.posts import PostService


router = APIRouter(
    prefix="/posts",
    tags=["posts"],
    responses={404: {"description": "Post not found"}},
)


@router.get("/")
async def read_posts(
    category_id: int | None = None,
    skip: int = 0,
    limit: int = 100,
    post_service: PostService = Depends(get_post_service),  # Инъекция сервиса поста
) -> Posts:
    """Получить список всех постов или постов по ID категории."""
    if category_id is not None:
        # Сервсис возрщает None или список постов, роутер обрабатывает None как 404
        posts = await post_service.get_posts_by_category(category_id=category_id, skip=skip, limit=limit)

        if posts is None:  # Сервсис вернул None, так как категория не найдена
            raise HTTPException(status_code=404, detail="Category not found")
    else:
        posts = await post_service.get_all_posts(skip=skip, limit=limit)
    return Posts(posts=[Post.model_validate(post) for post in posts])


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_post(post: PostBase, post_service: PostService = Depends(get_post_service)) -> Post:
    """Создать новый пост"""
    # Сервис вернёт None, если категория не найдена или другая бизнес логика запрещает создание
    db_post = await post_service.create_post(post=post)
    if db_post is None:
        # Здесь можно более точно определить причину, но мы упрощаем это, для простоты понимания
        raise HTTPException(status_code=400, detail="Invalid category_id or unable to create post")
    return Post.model_validate(db_post)


@router.get("/{post_id}")
async def read_post(post_id: int, post_service: PostService = Depends(get_post_service)) -> Post:
    """Получитьт пост по ID"""
    db_post = await post_service.get_post_by_id(post_id=post_id)
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return Post.model_validate(db_post)

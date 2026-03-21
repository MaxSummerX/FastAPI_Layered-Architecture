from collections.abc import Sequence

from app.models.posts import Post
from app.repositories.categories import CategoryRepository
from app.repositories.posts import PostRepository
from app.schemas.posts import PostBase


class PostService:
    def __init__(self, post_repo: PostRepository, category_repo: CategoryRepository) -> None:
        self.post_repo = post_repo
        self.category_repo = category_repo

    async def get_all_posts(self, skip: int = 0, limit: int = 100) -> Sequence[Post]:
        return await self.post_repo.get_all(skip=skip, limit=limit)

    async def get_post_by_id(self, post_id: int) -> Post | None:
        return await self.post_repo.get_by_id(post_id)

    async def get_posts_by_category(self, category_id: int, skip: int = 0, limit: int = 100) -> Sequence[Post] | None:
        category = await self.category_repo.get_by_id(category_id)
        if category is None:
            # Можем вернуть None или поднять спецефичное исключение сервисного уровня
            # Роутер обрабатывает это и вертнёт соответствующий HTTP ответ
            return None
        return await self.post_repo.get_by_category_id(category_id, skip=skip, limit=limit)

    async def create_post(self, post: PostBase) -> Post | None:
        # Бизнес-логика: проверяем существование кактегории перед созданием поста
        category = await self.category_repo.get_by_id(post.category_id)
        if category is None:
            return None  # Возвращаем None, если категория не найдена

        return await self.post_repo.create(title=post.title, content=post.content, category_id=post.category_id)

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.core.config import settings

# 创建数据库引擎
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,  # 每次从数据库连接池拿出连接之前先检测连接是否可用
    pool_recycle=3600,  # 连接超过3600秒，自动回收并重新建立
    echo=False  # 不在控制台打印SQL语句
)

# 创建会话工厂
SessionLocal = sessionmaker(
    bind=engine,  # 指定会话连接数据库引擎
    autocommit=False,  # 控制是否自动提交事务
    autoflush=False  # 控制是否自动刷新数据
)

# 创建ORM模型的基类
Base = declarative_base()


# 为每个请求创建独立数据库会话
def get_db():
    db = SessionLocal()
    try:
        # db 交给接口使用，接口执行完之后，再回来执行 finally 中的关闭逻辑
        yield db
    finally:
        db.close()

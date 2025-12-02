import time
from threading import Lock
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from app.core.config import settings


class TenantDBManager:
    def __init__(self, eviction_minutes: int = 30):
        # Master DB connection (stores tenant configs)
        self.master_engine = create_engine(
            settings.MASTER_DATABASE_URL,
            pool_pre_ping=True,
        )
        self.MasterSession = sessionmaker(
            bind=self.master_engine, autoflush=False, autocommit=False
        )

        # Dict to hold tenant DB pools
        # { tenant_id: {"engine": engine, "last_used": timestamp} }
        self.tenant_pools = {}
        self.lock = Lock()
        self.eviction_seconds = eviction_minutes * 60

    def get_tenant_config(self, tenant_id: str):
        """Fetch tenant DB config from master DB"""
        with self.MasterSession() as session:
            row = session.execute(
                text("""
                SELECT db_host, db_name, db_user, db_password
                FROM tenant_db
                WHERE organization_id = :tid
                """),
                {"tid": tenant_id},
            ).mappings().fetchone()

        if not row:
            raise Exception(f"Tenant {tenant_id} not found")

        return {
            "db_host": row["db_host"],
            "db_name": row["db_name"],
            "db_user": row["db_user"],
            "db_password": row["db_password"],
        }

    def get_engine(self, tenant_id: str):
        """Return or create a tenant DB engine (connection pool)"""
        with self.lock:
            now = time.time()

            # Already exists → update last_used
            if tenant_id in self.tenant_pools:
                self.tenant_pools[tenant_id]["last_used"] = now
                return self.tenant_pools[tenant_id]["engine"]

            # Create a new connection pool
            cfg = self.get_tenant_config(tenant_id)
            url = f"postgresql://{cfg['db_user']}:{cfg['db_password']}@{cfg['db_host']}/{cfg['db_name']}"
            engine = create_engine(url, pool_pre_ping=True)

            self.tenant_pools[tenant_id] = {"engine": engine, "last_used": now}
            return engine

    def evict_idle_pools(self):
        """Close and remove pools not used recently"""
        with self.lock:
            now = time.time()
            evict_list = [
                tid
                for tid, info in self.tenant_pools.items()
                if now - info["last_used"] > self.eviction_seconds
            ]
            for tid in evict_list:
                self.tenant_pools[tid]["engine"].dispose()
                del self.tenant_pools[tid]
                print(f"Evicted idle tenant pool: {tid}")


# Create a global instance to use everywhere
db_manager = TenantDBManager(eviction_minutes=30)

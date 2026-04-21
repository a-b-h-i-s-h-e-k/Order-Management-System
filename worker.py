import asyncio
from .logger import logger


async def send_order_notification(email: str, order_id: int):
    await asyncio.sleep(0.5)
    logger.info(f"Notification sent to {email} for order {order_id}")
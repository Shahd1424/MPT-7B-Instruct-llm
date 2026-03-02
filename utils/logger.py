import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')

def log_request(request_id: str, message: str):
    logging.info(f"[Request {request_id}] {message}")
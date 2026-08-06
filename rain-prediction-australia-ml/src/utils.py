import os
import logging


def setup_logging():
    """Configura el sistema de logging profesional."""

    os.makedirs("logs", exist_ok=True)

    logging.basicConfig(
        filename="logs/training.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        filemode="a"
    )

    console = logging.StreamHandler()
    console.setLevel(logging.INFO)
    console.setFormatter(logging.Formatter("%(levelname)s - %(message)s"))

    logging.getLogger("").addHandler(console)

    logging.info("Logging inicializado correctamente.")

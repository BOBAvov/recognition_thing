# -*- coding: utf-8 -*-
"""
Configuration and logging utilities
Утилиты для конфигурации и логирования
"""

import os
import sys
import yaml
from typing import Dict
from loguru import logger


def load_config() -> Dict:
    """
    Загружает конфигурацию из config.yml

    Returns:
        Dict: конфигурация приложения
    """
    config_path = "config.yml"
    if not os.path.exists(config_path):
        logger.error(f"❌ Файл конфигурации {config_path} не найден!")
        sys.exit(1)

    with open(config_path, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)

    logger.info("✅ Конфигурация загружена из config.yml")
    return config


def setup_logging(config: Dict) -> None:
    """
    Настраивает логирование на основе конфигурации

    Args:
        config: Dict с параметрами логирования
    """
    log_level = config['logging']['level']
    log_file = config['logging']['file']
    log_rotation = config['logging']['rotation']
    log_retention = config['logging']['retention']

    logger.remove()
    logger.add(
        sys.stderr,
        format="<level>{level: <8}</level> | {time:YYYY-MM-DD HH:mm:ss} | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>",
        level=log_level
    )
    logger.add(
        log_file,
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function} - {message}",
        level=log_level,
        rotation=log_rotation,
        retention=log_retention
    )


# Проверка GPU

Команда:

```bash
lspci | grep -Ei 'vga|3d|display'
```

Результат:

```text
00:02.0 VGA compatible controller: VMware SVGA II Adapter
```

`command -v nvidia-smi` не нашла утилиту. В перечне графических устройств виден виртуальный дисплейный адаптер. Вычислительный GPU гостевой системе не обнаружен.

Для AIassistant GPU внутри ВМ не требуется. Python формирует запрос и получает ответ по HTTPS, а вычисления модели выполняет GigaChat API.


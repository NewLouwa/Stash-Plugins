ARG STASH_IMAGE=stashapp/stash:v0.32.1
FROM ${STASH_IMAGE}
# Extend the official Alpine image without replacing its Python environment.
RUN apk add --no-cache py3-numpy py3-pillow py3-packaging py3-tenacity py3-requests \
        tesseract-ocr tesseract-ocr-data-eng \
    && python -m pip install --no-cache-dir --no-deps --only-binary=:all: \
        --target /opt/stash-plugin-deps mega.py==1.0.8 pytesseract==0.3.13 pycryptodome==3.23.0
ENV PYTHONPATH=/opt/stash-plugin-deps
RUN python -c "from mega import Mega; from Crypto.Cipher import AES; import numpy, requests, pytesseract; from PIL import Image; assert 'eng' in pytesseract.get_languages()" \
    && ffmpeg -version >/dev/null && ffprobe -version >/dev/null

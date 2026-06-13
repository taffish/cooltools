ARG COOLTOOLS_VERSION=0.7.1
ARG COOLTOOLS_TAG=v0.7.1
ARG COOLTOOLS_SDIST_URL=https://files.pythonhosted.org/packages/aa/54/e4775adfafcc8e844a2bfc54b8474527457a842d1666741c5cf57a252b0a/cooltools-0.7.1.tar.gz
ARG COOLTOOLS_SDIST_SHA256=1f12494add7b1271b71e418d10d060e1dac906a021fc2bd691e91f5599010051
ARG PYTHON_VERSION=3.10
ARG DEBIAN_MIRROR=http://deb.debian.org/debian
ARG DEBIAN_SECURITY_MIRROR=http://deb.debian.org/debian-security
ARG PIP_INDEX_URL=https://pypi.org/simple

FROM python:${PYTHON_VERSION}-slim-bookworm AS builder

ARG COOLTOOLS_VERSION
ARG COOLTOOLS_TAG
ARG COOLTOOLS_SDIST_URL
ARG COOLTOOLS_SDIST_SHA256
ARG PYTHON_VERSION
ARG DEBIAN_MIRROR
ARG DEBIAN_SECURITY_MIRROR
ARG PIP_INDEX_URL

ENV DEBIAN_FRONTEND=noninteractive
ENV PIP_DISABLE_PIP_VERSION_CHECK=1
ENV PIP_NO_CACHE_DIR=1
ENV PIP_DEFAULT_TIMEOUT=120
ENV PIP_RETRIES=5
ENV PIP_INDEX_URL=${PIP_INDEX_URL}
ENV PYTHONNOUSERSITE=1
ENV MPLBACKEND=Agg
ENV OPENBLAS_NUM_THREADS=1
ENV OMP_NUM_THREADS=1
ENV NUMBA_CACHE_DIR=/tmp/numba-cache
ENV XDG_CACHE_HOME=/tmp

RUN set -eux; \
    sed -i \
      -e "s|http://deb.debian.org/debian-security|${DEBIAN_SECURITY_MIRROR}|g" \
      -e "s|http://deb.debian.org/debian|${DEBIAN_MIRROR}|g" \
      /etc/apt/sources.list.d/debian.sources; \
    for attempt in 1 2 3; do \
      if apt-get -o Acquire::Retries=3 update \
       && apt-get -o Acquire::Retries=3 install -y --no-install-recommends \
            build-essential \
            ca-certificates \
            curl \
            libtbb12 \
            libopenblas-dev \
            pkg-config \
            tar; then \
        break; \
      fi; \
      if [ "$attempt" = "3" ]; then exit 1; fi; \
      apt-get clean; \
      rm -rf /var/lib/apt/lists/*; \
      sleep 5; \
    done; \
    rm -rf /var/lib/apt/lists/*

RUN set -eux; \
    python -m venv /opt/cooltools/venv

ENV PATH=/opt/cooltools/venv/bin:${PATH}
ENV LD_LIBRARY_PATH=/opt/cooltools/venv/lib/python3.10/site-packages/numpy.libs:/opt/cooltools/venv/lib/python3.10/site-packages/scipy.libs:/opt/cooltools/venv/lib/python3.10/site-packages/scikit_learn.libs:/opt/cooltools/venv/lib/python3.10/site-packages/skimage.libs

WORKDIR /tmp/build

RUN set -eux; \
    python -m pip install --upgrade pip setuptools wheel; \
    python -m pip install "asciitree==0.3.3"; \
    python -m pip install --only-binary=:all: \
      "numpy==1.26.4" \
      "cython==3.0.10" \
      "bioframe==0.7.2" \
      "click==8.1.7" \
      "cooler==0.10.4" \
      "joblib==1.4.2" \
      "matplotlib==3.9.0" \
      "multiprocess==0.70.16" \
      "numba==0.60.0" \
      "pandas==2.2.2" \
      "scikit-image==0.24.0" \
      "scikit-learn==1.5.0" \
      "scipy==1.13.1"; \
    curl --retry 5 --retry-delay 2 --retry-all-errors -fsSL \
      "${COOLTOOLS_SDIST_URL}" \
      -o cooltools.tar.gz; \
    echo "${COOLTOOLS_SDIST_SHA256}  cooltools.tar.gz" | sha256sum -c -; \
    mkdir source; \
    tar -xzf cooltools.tar.gz -C source --strip-components=1; \
    python -m pip install --no-build-isolation --no-deps ./source; \
    python -m pip check; \
    mkdir -p /opt/cooltools/share/doc/cooltools /opt/cooltools/share/licenses/cooltools /opt/cooltools/share/testdata; \
    cp -a source/README.md source/requirements.txt source/pyproject.toml source/setup.py /opt/cooltools/share/doc/cooltools/; \
    cp -a source/LICENSE /opt/cooltools/share/licenses/cooltools/LICENSE; \
    python -m pip freeze --all | sort > /opt/cooltools/share/doc/cooltools/python-packages.txt; \
    { \
      printf "name=cooltools\n"; \
      printf "version=%s\n" "${COOLTOOLS_VERSION}"; \
      printf "tag=%s\n" "${COOLTOOLS_TAG}"; \
      printf "source=%s\n" "${COOLTOOLS_SDIST_URL}"; \
      printf "source_sha256=%s\n" "${COOLTOOLS_SDIST_SHA256}"; \
      printf "repo=https://github.com/open2c/cooltools\n"; \
      printf "runtime_install=PyPI source distribution installed with pip --no-build-isolation --no-deps after pinned Python dependencies\n"; \
      printf "python=%s\n" "${PYTHON_VERSION}"; \
      printf "cooler=0.10.4\n"; \
    } > /opt/cooltools/share/doc/cooltools/source.txt; \
    rm -rf /tmp/build

COPY docker/cooltools_smoke.py /opt/cooltools/share/testdata/cooltools_smoke.py

RUN set -eux; \
    chmod 0755 /opt/cooltools/share/testdata/cooltools_smoke.py; \
    cooltools --version 2>&1 | grep -F "${COOLTOOLS_VERSION}" >/dev/null; \
    cooltools --help 2>&1 | grep -F "expected-cis" >/dev/null; \
    cooltools coverage --help 2>&1 | grep -F "Calculate the sums of cis" >/dev/null; \
    python -c 'import importlib.metadata as md; import bioframe, cooler, cooltools, click, h5py, joblib, matplotlib, multiprocess, numba, numpy, pandas, scipy, skimage, sklearn; assert md.version("cooltools") == "0.7.1"; print(cooltools.__version__)' | grep -Fx "${COOLTOOLS_VERSION}" >/dev/null; \
    tmp=/tmp/taf-cooltools-builder-check; \
    rm -rf "$tmp"; \
    mkdir -p "$tmp"; \
    python /opt/cooltools/share/testdata/cooltools_smoke.py "$tmp"; \
    cooler info "$tmp/tiny.cool" | grep -F "nbins" >/dev/null; \
    cooltools coverage --ignore-diags 0 "$tmp/tiny.cool" -o "$tmp/coverage.tsv"; \
    test -s "$tmp/coverage.tsv"; \
    grep -F "cov_cis_raw" "$tmp/coverage.tsv" >/dev/null; \
    rm -rf "$tmp"; \
    find /opt/cooltools/venv -type f -name '*.so' -print0 | xargs -0 -r ldd > /tmp/cooltools-ldd.txt; \
    if grep -F "not found" /tmp/cooltools-ldd.txt; then exit 1; fi

FROM python:${PYTHON_VERSION}-slim-bookworm

ARG COOLTOOLS_VERSION
ARG PYTHON_VERSION
ARG DEBIAN_MIRROR
ARG DEBIAN_SECURITY_MIRROR

ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONNOUSERSITE=1
ENV MPLBACKEND=Agg
ENV OPENBLAS_NUM_THREADS=1
ENV OMP_NUM_THREADS=1
ENV NUMBA_CACHE_DIR=/tmp/numba-cache
ENV XDG_CACHE_HOME=/tmp
ENV PATH=/opt/cooltools/venv/bin:${PATH}
ENV LD_LIBRARY_PATH=/opt/cooltools/venv/lib/python3.10/site-packages/numpy.libs:/opt/cooltools/venv/lib/python3.10/site-packages/scipy.libs:/opt/cooltools/venv/lib/python3.10/site-packages/scikit_learn.libs:/opt/cooltools/venv/lib/python3.10/site-packages/skimage.libs
ENV COOLTOOLS_HOME=/opt/cooltools
ENV COOLTOOLS_TESTDATA=/opt/cooltools/share/testdata

RUN set -eux; \
    sed -i \
      -e "s|http://deb.debian.org/debian-security|${DEBIAN_SECURITY_MIRROR}|g" \
      -e "s|http://deb.debian.org/debian|${DEBIAN_MIRROR}|g" \
      /etc/apt/sources.list.d/debian.sources; \
    for attempt in 1 2 3; do \
      if apt-get -o Acquire::Retries=3 update \
       && apt-get -o Acquire::Retries=3 install -y --no-install-recommends \
            bash \
            ca-certificates \
            libgfortran5 \
            libgomp1 \
            libopenblas0-pthread \
            libtbb12 \
            libstdc++6; then \
        break; \
      fi; \
      if [ "$attempt" = "3" ]; then exit 1; fi; \
      apt-get clean; \
      rm -rf /var/lib/apt/lists/*; \
      sleep 5; \
    done; \
    rm -rf /var/lib/apt/lists/*

COPY --from=builder /opt/cooltools /opt/cooltools

RUN set -eux; \
    command -v cooltools >/dev/null; \
    command -v cooler >/dev/null; \
    command -v python >/dev/null; \
    command -v python3 >/dev/null; \
    command -v bash >/dev/null; \
    cooltools --version 2>&1 | grep -F "${COOLTOOLS_VERSION}" >/dev/null; \
    cooltools --help 2>&1 | grep -F "expected-cis" >/dev/null; \
    cooltools --help 2>&1 | grep -F "insulation" >/dev/null; \
    cooltools --help 2>&1 | grep -F "genome" >/dev/null; \
    cooltools coverage --help 2>&1 | grep -F "Calculate the sums of cis" >/dev/null; \
    python -c 'import importlib.metadata as md; import bioframe, cooler, cooltools, click, h5py, joblib, matplotlib, multiprocess, numba, numpy, pandas, scipy, skimage, sklearn; assert md.version("cooltools") == "0.7.1"; print(cooltools.__version__)' | grep -Fx "${COOLTOOLS_VERSION}" >/dev/null; \
    test -s /opt/cooltools/share/doc/cooltools/source.txt; \
    test -s /opt/cooltools/share/doc/cooltools/python-packages.txt; \
    test -s /opt/cooltools/share/licenses/cooltools/LICENSE; \
    tmp=/tmp/taf-cooltools-runtime-check; \
    rm -rf "$tmp"; \
    mkdir -p "$tmp"; \
    python /opt/cooltools/share/testdata/cooltools_smoke.py "$tmp"; \
    cooler info "$tmp/tiny.cool" | grep -F "nbins" >/dev/null; \
    cooltools coverage --ignore-diags 0 "$tmp/tiny.cool" -o "$tmp/coverage.tsv"; \
    test -s "$tmp/coverage.tsv"; \
    grep -F "cov_cis_raw" "$tmp/coverage.tsv" >/dev/null; \
    printf 'chr1\t3000\nchr2\t2000\n' > "$tmp/chrom.sizes"; \
    cooltools genome binnify --all-names "$tmp/chrom.sizes" 1000 > "$tmp/bins.bed"; \
    grep -F "chr1" "$tmp/bins.bed" >/dev/null; \
    grep -F "chr2" "$tmp/bins.bed" >/dev/null; \
    find /opt/cooltools/venv -type f -name '*.so' -print0 | xargs -0 -r ldd > /tmp/cooltools-ldd.txt; \
    if grep -F "not found" /tmp/cooltools-ldd.txt; then exit 1; fi; \
    rm -rf "$tmp"

WORKDIR /data

ENV TAFFISH_ENV=TAFFISH
ENV TAFFISH_NAME=cooltools

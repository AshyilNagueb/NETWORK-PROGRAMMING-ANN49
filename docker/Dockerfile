# Use an official, minimal Python 3.10 platform as a parent
FROM python:3.10-slim

# Set non-interactive configuration and metadata
ENV DEBIAN_FRONTEND=noninteractive
LABEL description="SECR3253 Network Automation Control Host"
LABEL student.author="Iman <iman@mail.utm.my>"

# Install foundational system utilities and SSH dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    openssh-client \
    iproute2 \
    curl \
    git \
    procps \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Establish execution workspace inside the container
WORKDIR /workspace

# Install system monitoring and automation dependencies
RUN pip install --no-cache-dir \
    ansible==8.5.0 \
    psutil==5.9.5 \
    py-cpuinfo==9.0.0

# Install the verified Cisco IOS network management collection
RUN ansible-galaxy collection install cisco.ios:11.4.2 --force

# Default command keeps the orchestrator container active for interactive commands
CMD ["tail", "-f", "/dev/null"]

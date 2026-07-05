#!/usr/bin/env python3
"""
SECR3253 Network Programming Group Assignment - Telemetry Script
Developed by: Syahmi <syahmi@mail.utm.my>
"""

import os
import sys
import socket
import datetime
import subprocess
import platform
import psutil
import cpuinfo

def convert_bytes_to_human(byte_value):
    """Calculates scaling transformations to print data sizes in human-readable metrics."""
    for unit in:
        if byte_value < 1024.0:
            return f"{byte_value:.2f} {unit}"
        byte_value /= 1024.0
    return f"{byte_value:.2f} EB"

def gather_telemetry_details():
    try:
        # 1. Fetch system hostname
        hostname_node = socket.gethostname()
        
        # 2. Get local system timestamp
        system_datetime = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # 3. CPU Core and Architecture Gathers
        logical_cores = psutil.cpu_count(logical=True)
        physical_cores = psutil.cpu_count(logical=False)
        cpu_utilization = psutil.cpu_percent(interval=1.0)
        
        # Fetch physical model branding information using py-cpuinfo
        try:
            processor_brand = cpuinfo.get_cpu_info().get('brand_raw', 'Standard Hardware Platform')
        except Exception:
            processor_brand = platform.processor() or "Generic CPU Architecture"

        # 4. Memory Allocations
        memory_stats = psutil.virtual_memory()
        total_ram = memory_stats.total
        allocated_ram = memory_stats.used
        available_ram = memory_stats.available
        ram_percentage = memory_stats.percent

        # 5. Disk Consumption Analysis
        disk_stats = psutil.disk_usage('/')
        total_disk = disk_stats.total
        used_disk = disk_stats.used
        free_disk = disk_stats.free
        disk_percentage = disk_stats.percent

        # 6. Logged-In Sessions
        active_sessions =
        try:
            for user in psutil.users():
                active_sessions.append(f"User: {user.name} | TTY: {user.terminal or 'N/A'} | Host: {user.host or 'local'}")
        except Exception:
            # Fallback to checking active sessions using the Linux 'who' command
            try:
                raw_who = subprocess.check_output("who", shell=True).decode("utf-8").strip()
                active_sessions = raw_who.split("\n") if raw_who else
            except subprocess.SubprocessError:
                active_sessions = ["Operational access logs inaccessible."]

        if not active_sessions:
            active_sessions = ["No active user sessions found."]

        # 7. CPU-Intensive Processes (Top 5)
        raw_processes_list =
        for proc in psutil.process_iter(attrs=['pid', 'name', 'username', 'cpu_percent']):
            try:
                proc.cpu_percent()
                raw_processes_list.append(proc)
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass

        # Brief delay to compute process CPU usage deltas
        psutil.cpu_percent(interval=0.1)

        cleaned_process_list =
        for proc in raw_processes_list:
            try:
                cpu_util = proc.cpu_percent()
                cleaned_process_list.append({
                    'pid': proc.info['pid'],
                    'name': proc.info['name'],
                    'user': proc.info['username'] or 'root',
                    'cpu': cpu_util
                })
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass

        # Sort processes by CPU usage descending and take the top 5
        top_processes = sorted(cleaned_process_list, key=lambda x: x['cpu'], reverse=True)[:5]

        # Present the structured system status report
        print("=" * 80)
        print("                  LINUX SYSTEM TELEMETRY MONITOR REPORT")
        print("=" * 80)
        print(f" Node Hostname             : {hostname_node}")
        print(f" Current Timestamp         : {system_datetime}")
        print("-" * 80)
        print(" CPU HARDWARE AND RECURRING LOAD:")
        print(f"   Architecture branding   : {processor_brand}")
        print(f"   Physical Processors     : {physical_cores}")
        print(f"   Logical Schedulers      : {logical_cores}")
        print(f"   Instantaneous Processor Load : {cpu_utilization}%")
        print("-" * 80)
        print(" PHYSICAL MEMORY METRICS (RAM):")
        print(f"   Total Physical Installed : {convert_bytes_to_human(total_ram)}")
        print(f"   Active RAM Allocation    : {convert_bytes_to_human(allocated_ram)} ({ram_percentage}%)")
        print(f"   Unallocated System RAM   : {convert_bytes_to_human(available_ram)}")
        print("-" * 80)
        print(" FILE SYSTEM ALLOCATIONS (ROOT /):")
        print(f"   System Volume Capacity  : {convert_bytes_to_human(total_disk)}")
        print(f"   Allocated Partition Size: {convert_bytes_to_human(used_disk)} ({disk_percentage}%)")
        print(f"   Free Operating Storage  : {convert_bytes_to_human(free_disk)}")
        print("-" * 80)
        print(" CURRENT ACTIVE USER SESSIONS:")
        for idx, session in enumerate(active_sessions, 1):
            print(f"   [{idx}] {session}")
        print("-" * 80)
        print(" TOP 5 ACTIVE SYSTEM PROCESSES BY CPU UTILIZATION:")
        print(f"   {'PID':<8} {'USER':<12} {'CPU%':<8} {'PROCESS COMMAND'}")
        for p in top_processes:
            print(f"   {p['pid']:<8} {p['user']:<12} {p['cpu']:<8.2f} {p['name']}")
        print("=" * 80)

    except Exception as error:
        print(f"CRITICAL: Failed to retrieve system telemetry variables: {error}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    gather_telemetry_details()

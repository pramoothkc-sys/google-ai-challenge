"""
Day 2 – Environment Verification Script
Google – The Big Code, Week 1 Foundations

Uses only Python's built-in 'sys' and 'platform' standard modules
(no external libraries required) to display basic setup details.
"""

import platform
import sys

print("--- Python Environment Check ---")
print("Python version :", sys.version)
print("Executable path:", sys.executable)
print("Operating sys  :", platform.system(), platform.release())
print("Status         : Environment check completed successfully.")

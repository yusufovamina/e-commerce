"""
Initialize MongoDB connection on Django startup.
"""
import mongoengine
import os

# MongoDB connection will be established lazily when first accessed
# This avoids connection issues during Django setup


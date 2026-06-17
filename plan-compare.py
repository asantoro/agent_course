import os
import json
import argparse
from dotenv import load_dotenv
from openai import OpenAI
from anthropic import Anthropic
from IPython.display import Markdown, display

def load_problem(filename):
    request = open(filename, 'r')
    messages = [{"role": "user", "content": request}]
    return messages


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-file", "-i", required=True, help="Path to input file")
    args = parser.parse_args()
    print(args)

if __name__ == "__main__":
    main()
import sys
print("Python path:", sys.executable)
print("Python version:", sys.version)

try:
    import ollama
    print("✓ Ollama imported successfully!")
    
    # Test simple chat
    response = ollama.chat(model='llama2', messages=[{'role': 'user', 'content': 'Hello'}])
    print("✓ Ollama response received!")
    print("Response:", response['message']['content'][:100] + "...")
    
except ImportError as e:
    print("✗ Import Error:", e)
    print("Try: pip install ollama")
except Exception as e:
    print("✗ Other Error:", e)
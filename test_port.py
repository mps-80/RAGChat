#!/usr/bin/env python3
"""
Test script to check if port 8501 is free
"""

import socket
import sys

def test_port(port):
    """Test if a port is available."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        result = sock.connect_ex(('localhost', port))
        if result == 0:
            print(f"❌ Port {port} is in use")
            return False
        else:
            print(f"✅ Port {port} is free")
            return True
    except Exception as e:
        print(f"❌ Error testing port {port}: {e}")
        return False
    finally:
        sock.close()

if __name__ == "__main__":
    print("🔍 Testing port availability...")
    
    # Test port 8501
    port_8501_free = test_port(8501)
    
    # Test port 8502
    port_8502_free = test_port(8502)
    
    if port_8501_free:
        print("\n✅ Port 8501 is available for Streamlit Cloud!")
    else:
        print("\n⚠️  Port 8501 is still in use. Try restarting your system or waiting a few minutes.")
        print("   You can also use port 8502 for testing locally.")
    
    sys.exit(0 if port_8501_free else 1)



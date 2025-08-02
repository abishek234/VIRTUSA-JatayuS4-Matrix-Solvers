
#!/usr/bin/env python3


import os
import sys
import subprocess
import json
from flask import Flask, render_template, jsonify, render_template_string, request, redirect, url_for
from flask_cors import CORS
import threading
import time

app = Flask(__name__)
CORS(app)

# Track running services - Updated to reflect current modules
running_services = {
    "regression": {"port": 5002, "process": None, "status": "stopped", "name": "AI Regression Testing", "description": "AI-powered workflow regression testing"},
    "load_tester": {"port": 5003, "process": None, "status": "stopped", "name": "Swarm AI Load Testing", "description": "Distributed AI load testing with intelligent agents"}
}

@app.route('/')
def index():
    """Professional landing page"""
    
    return render_template('landing.html', services=running_services)
    

@app.route('/api/start-service/<service_name>')
def start_service(service_name):
    """Start a specific service"""
    if service_name not in running_services:
        return jsonify({"error": "Service not found"}), 404
    
    service = running_services[service_name]
    
    if service["status"] == "running":
        return jsonify({"message": f"{service_name} is already running", "port": service["port"]})
    
    try:
        # Map service names to Python files
        file_map = {
            "regression": "regression_tester.py",
            "load_tester": "load_tester.py" 
        }
        
        if service_name in file_map:
            # Start the service as a subprocess
            process = subprocess.Popen([
                sys.executable, file_map[service_name]
            ])
            
            service["process"] = process
            service["status"] = "running"
            
            return jsonify({
                "message": f"{service['name']} started successfully",
                "port": service["port"],
                "url": f"http://localhost:{service['port']}"
            })
    
    except Exception as e:
        service["status"] = "failed"
        return jsonify({"error": str(e)}), 500

@app.route('/api/stop-service/<service_name>')
def stop_service(service_name):
    """Stop a specific service"""
    if service_name not in running_services:
        return jsonify({"error": "Service not found"}), 404
    
    service = running_services[service_name]
    
    if service["process"]:
        service["process"].terminate()
        service["process"] = None
    
    service["status"] = "stopped"
    return jsonify({"message": f"{service['name']} stopped"})

@app.route('/api/services-status')
def get_services_status():
    """Get status of all services"""
    # Create a serializable version of running_services
    serializable_services = {}
    for service_name, service in running_services.items():
        # Check if the process is still running
        if service["process"] and service["process"].poll() is None:
            status = "running"
        else:
            status = "stopped" if not service["process"] else "stopped"  # Treat terminated processes as stopped
            if service["process"]:
                service["process"] = None  # Clean up terminated process reference
        
        serializable_services[service_name] = {
            "port": service["port"],
            "status": status,
            "name": service["name"],
            "description": service["description"]
        }
    
    return jsonify(serializable_services)

if __name__ == '__main__':
    print("🚀 AURA TEST - Professional AI Testing Platform")
    print("=" * 60)
    print("📊 Landing Page: http://localhost:5000")
    print("🔧 Service Endpoints:")
    print("   • Quantum Regression Tester: http://localhost:5002")
    print("   • Quantum Neural Load Tester: http://localhost:5003")
    print("=" * 60)
    print("✨ Professional Landing Page Features:")
    print("   • Modern responsive design")
    print("   • Smooth animations and transitions")
    print("   • Real-time service status indicators")
    print("   • One-click service launching")
    print("=" * 60)
    
    try:
        app.run(host='0.0.0.0', port=5000, debug=False)
    except KeyboardInterrupt:
        print("\n🛑 Shutting down AURA TEST platform...")
        # Stop all running services
        for name, service in running_services.items():
            if service["process"]:
                service["process"].terminate()
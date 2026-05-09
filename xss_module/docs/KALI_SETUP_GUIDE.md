# XSS Module - Kali Linux Installation Guide

## 🐉 For Kali Linux Users

This guide is specifically for setting up the XSS Payload Generator on Kali Linux.

---

## ✅ Prerequisites Check

```bash
# Check Python version (should be 3.8+)
python3 --version

# Check pip3
pip3 --version

# Check git
git --version
```

If anything is missing:
```bash
sudo apt update
sudo apt install python3 python3-pip git -y
```

---

## 📥 Installation Steps

### Method 1: From GitHub (Recommended)

```bash
# 1. Navigate to home directory
cd ~

# 2. Clone the repository
git clone <your-github-repo-url>
cd xss-module

# 3. Create virtual environment
python3 -m venv venv

# 4. Activate virtual environment
source venv/bin/activate

# 5. Install dependencies
pip3 install -r requirements.txt

# 6. Make executable
chmod +x xss_generator.py

# 7. Test installation
python3 xss_generator.py --help
```

### Method 2: From Downloaded Files

```bash
# 1. Extract the zip file
cd ~/Downloads
unzip xss-module.zip

# 2. Move to home directory
mv xss-module ~
cd ~/xss-module

# 3. Create virtual environment
python3 -m venv venv

# 4. Activate virtual environment
source venv/bin/activate

# 5. Install dependencies
pip3 install -r requirements.txt

# 6. Make executable
chmod +x xss_generator.py

# 7. Test installation
python3 xss_generator.py --help
```

---

## 🚀 Quick Test Commands

### Test 1: Basic Functionality
```bash
python3 xss_generator.py
```

### Test 2: Help Menu
```bash
python3 xss_generator.py --help
```

### Test 3: List Contexts
```bash
python3 xss_generator.py --list-contexts
```

### Test 4: Generate HTML Payloads
```bash
python3 xss_generator.py --context html
```

### Test 5: Export to JSON
```bash
python3 xss_generator.py --export-json test.json
cat test.json | head -20
```

---

## 🔧 Kali Linux Specific Tips

### Using with Burp Suite

1. Generate payloads:
```bash
python3 xss_generator.py --export-txt burp_payloads.txt
```

2. In Burp Suite:
   - Go to Intruder → Payloads
   - Load from file → Select `burp_payloads.txt`

### Using with OWASP ZAP

1. Generate payloads:
```bash
python3 xss_generator.py --export-txt zap_payloads.txt
```

2. In OWASP ZAP:
   - Tools → Options → Fuzzer
   - Add custom file → Select `zap_payloads.txt`

### Terminal Color Support

Kali Linux supports colored output by default. If colors don't work:

```bash
# Install colorama
pip3 install colorama

# Or run without colors (tool still works)
python3 xss_generator.py 2>&1 | cat
```

---

## 📂 Recommended Directory Structure in Kali

```bash
# Create dedicated security tools directory
mkdir -p ~/security-tools/payload-framework
cd ~/security-tools/payload-framework

# Clone/place the module here
git clone <repo> xss-module
cd xss-module

# Setup virtual environment
python3 -m venv venv
source venv/bin/activate
pip3 install -r requirements.txt
```

---

## 🛠️ Troubleshooting Kali Linux

### Issue: "pip3: command not found"
```bash
sudo apt update
sudo apt install python3-pip -y
```

### Issue: "Permission denied"
```bash
chmod +x xss_generator.py
# Or run with python3
python3 xss_generator.py
```

### Issue: "ModuleNotFoundError: No module named 'colorama'"
```bash
# Activate virtual environment first
source venv/bin/activate
pip3 install -r requirements.txt

# Or install globally
pip3 install colorama --break-system-packages
```

### Issue: Virtual environment activation fails
```bash
# Install venv module
sudo apt install python3-venv -y

# Then retry
python3 -m venv venv
source venv/bin/activate
```

---

## ⚡ Performance Optimization

### For Faster Execution

```bash
# Use PyPy (if available)
sudo apt install pypy3 -y
pypy3 xss_generator.py

# Or optimize Python
python3 -O xss_generator.py
```

---

## 🔐 Security Best Practices in Kali

### Virtual Environment (Recommended)

Always use virtual environments:
```bash
# Create
python3 -m venv venv

# Activate
source venv/bin/activate

# Deactivate when done
deactivate
```

### File Permissions

```bash
# Make only your user can execute
chmod 700 xss_generator.py

# Create secure output directory
mkdir -p output
chmod 700 output
```

---

## 🧪 Testing with Vulnerable Apps in Kali

### DVWA (Damn Vulnerable Web Application)

```bash
# Install DVWA
sudo apt install dvwa -y

# Start Apache & MySQL
sudo systemctl start apache2
sudo systemctl start mysql

# Access DVWA
firefox http://localhost/dvwa &

# Use XSS module to test
python3 xss_generator.py --context html --export-txt dvwa_test.txt
```

### bWAPP

```bash
# Install bWAPP
sudo apt install bwapp -y

# Start services
sudo systemctl start apache2
sudo systemctl start mysql

# Access bWAPP
firefox http://localhost/bwapp &
```

---

## 📱 Kali Linux Terminal Setup

### Add Alias for Quick Access

```bash
# Add to ~/.bashrc or ~/.zshrc
echo 'alias xss-gen="cd ~/xss-module && source venv/bin/activate && python3 xss_generator.py"' >> ~/.bashrc

# Reload
source ~/.bashrc

# Now you can run:
xss-gen --help
```

### Create Desktop Shortcut

```bash
cat > ~/Desktop/XSS-Generator.desktop << 'EOF'
[Desktop Entry]
Type=Application
Name=XSS Payload Generator
Exec=gnome-terminal -- bash -c "cd ~/xss-module && source venv/bin/activate && python3 xss_generator.py; exec bash"
Icon=utilities-terminal
Categories=Security;
EOF

chmod +x ~/Desktop/XSS-Generator.desktop
```

---

## 🔍 Integration with Kali Tools

### With Metasploit

```bash
# Export payloads for custom Metasploit modules
python3 xss_generator.py --export-json metasploit_payloads.json
```

### With Nikto

```bash
# Generate payloads for web scanner
python3 xss_generator.py --context all --export-txt nikto_payloads.txt
```

### With SQLMap

```bash
# Generate XSS payloads to test alongside SQLi
python3 xss_generator.py --export-txt sqlmap_xss.txt
```

---

## 📊 Monitoring & Logging

### Log Output

```bash
# Save output to log file
python3 xss_generator.py --export-json payloads.json 2>&1 | tee xss_gen.log

# View logs
cat xss_gen.log
```

### Check Generated Files

```bash
# List all generated payloads
ls -lh output/

# Check JSON structure
cat output/sample_payloads.json | jq '.'

# Count payloads
cat output/sample_payloads.json | jq '.metadata.total_payloads'
```

---

## 🎯 Kali Linux Workflow Example

### Complete Testing Workflow

```bash
# 1. Activate environment
cd ~/xss-module
source venv/bin/activate

# 2. Generate payloads for specific context
python3 xss_generator.py --context html --export-txt html_test.txt

# 3. Start DVWA
sudo systemctl start apache2 mysql
firefox http://localhost/dvwa &

# 4. Test payloads manually or with Burp
# Load html_test.txt into Burp Intruder

# 5. Generate bypass payloads if filters detected
python3 xss_generator.py --show-bypass --export-txt bypass_test.txt

# 6. Export results
python3 xss_generator.py --export-json final_results.json

# 7. Deactivate when done
deactivate
```

---

## 🚨 Important Reminders for Kali Users

⚠️ **Kali Linux is a penetration testing distribution**
- Only use on authorized systems
- Set up local vulnerable apps for practice
- Never test on production systems
- Always have written authorization

✅ **Legal Testing Environments**
- DVWA (localhost)
- bWAPP (localhost)
- WebGoat (localhost)
- Your own VMs/containers

❌ **Never Test On**
- Public websites without authorization
- Company systems without written permission
- Educational institutions without approval
- Government systems

---

## 📚 Additional Kali Resources

### Official Documentation
- Kali Linux Docs: https://www.kali.org/docs/
- Kali Tools: https://www.kali.org/tools/

### Practice Platforms
- HackTheBox: https://www.hackthebox.com/
- TryHackMe: https://tryhackme.com/
- PentesterLab: https://pentesterlab.com/

---

## ✨ Pro Tips for Kali Users

1. **Use tmux/screen** for multiple terminals
2. **Keep Kali updated**: `sudo apt update && sudo apt upgrade`
3. **Use virtual environments** for all Python projects
4. **Document your tests** with screenshots and notes
5. **Practice on local VMs** before real assessments
6. **Join security communities** for learning

---

## 🎓 Next Steps

1. ✅ Install the module
2. ✅ Test basic functionality
3. ✅ Practice on DVWA/bWAPP
4. ✅ Learn about XSS contexts
5. ✅ Understand bypass techniques
6. ✅ Integrate with team framework
7. ✅ Document your findings

---

**Happy (Ethical) Hacking!** 🛡️

*Developed for Air University - Use Responsibly*

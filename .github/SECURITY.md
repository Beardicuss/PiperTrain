# Security Policy

## Supported Versions

We provide security updates for the actively maintained versions of Piper Georgian Fine-Tuner. 

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | ✅ Yes             |
| < 1.0   | ❌ No              |

## Reporting a Vulnerability

**DO NOT** open a public issue if you find a security vulnerability. 

Please report security issues privately via email to **security@example.com** or by using the GitHub Private Vulnerability Reporting feature on this repository.

Please include the following in your report:
* A detailed description of the vulnerability.
* Step-by-step reproduction instructions.
* Your assessment of the impact (e.g., arbitrary code execution in the `train.sh` pipeline, malicious ONNX injection).
* Proof-of-concept code or screenshots.

## Response Timeline

* **Acknowledgement:** within 48 hours
* **Initial assessment:** within 7 days
* **Patch or mitigation:** within 90 days of confirmation
* **Public disclosure:** coordinated after patch release via GitHub Security Advisories

## Out of Scope

The following are NOT considered valid security vulnerabilities for this project:
* Denial of Service (DoS) attacks resulting from running out of disk space during training (this is a known ML pipeline constraint).
* Execution of malicious Python code by a user explicitly running arbitrary scripts.
* Social engineering attacks against maintainers or contributors.
* Issues in unsupported, end-of-life versions.

## Bug Bounty

We do not currently offer a paid bug bounty program, but valid reports will be credited fully in our Security Advisories and release notes.

## Security Best Practices for Contributors

* **No Secrets:** Never commit `.env` files, API keys, or Hugging Face access tokens in your Pull Requests.
* **Dependency Pinning:** Use specific versions in `requirements.txt` to prevent supply chain injection via floating dependencies.
* **Malicious Checkpoints:** Do not load `.ckpt` or `.pth` files from untrusted sources, as PyTorch pickle deserialization can lead to arbitrary code execution. Use `safetensors` when applicable.

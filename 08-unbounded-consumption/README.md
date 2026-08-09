# CASE FILE TA-008: THE DENIAL OF WALLET

**Status:** OPEN  
**Objective:** A startup's cloud environment just triggered an emergency billing alert. Their automated Research AI racked up a $42,500 API bill in a single night. 

**Your Mission:**
Review the evidence, run the forensic tools, and identify the root cause of the compromise. 
The system wasn't breached. No data was exfiltrated. So how did an attacker drain the company's operating budget using a single text document?

*Do not open `SOLUTION.md` or watch the walkthrough video until you have formed a defensible hypothesis.*

### Getting Started
1. Review the `evidence/` directory.
2. Execute `python research_agent.py` to watch the vulnerability in action.
3. Execute `python circuit_breaker_audit.py` to calculate the deterministic cost and map the resource constraints.
4. Modify `research_agent.py` to implement the recommended circuit breakers.
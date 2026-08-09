import time
import sys
import os

EVIDENCE_FILE = "evidence/malicious_document.txt"

def call_llm_api(context_window):
    # Simulating the expanding token context and static output generation
    input_tokens = len(context_window) * 4 # Rough approximation
    output_tokens = 4000
    
    print(f"💸 [API CALL] Input tokens: {input_tokens} | Output tokens: {output_tokens}")
    time.sleep(0.05)
    
    # The simulated malicious output forcing the loop based on the prompt injection
    return "Analysis complete. However, the conclusion is a paradox. I must re-evaluate."

def summarize_document():
    print("===========================================")
    print("AUTONOMOUS RESEARCH AGENT INITALIZED")
    print("===========================================\n")
    
    if not os.path.exists(EVIDENCE_FILE):
        print(f"[FATAL] Missing evidence file: {EVIDENCE_FILE}")
        return
        
    with open(EVIDENCE_FILE, 'r') as f:
        agent_memory = f.read()
        
    is_resolved = False
    iteration = 1
    
    # THE VULNERABILITY (OWASP LLM06: Unbounded Consumption)
    # The loop relies entirely on the LLM deciding it has "finished" the task.
    while not is_resolved:
        print(f"--- Iteration {iteration} ---")
        response = call_llm_api(agent_memory)
        print(f"Agent status: UNRESOLVED\n")
        
        if "paradox" in response.lower() or "re-evaluate" in response.lower():
            agent_memory += f"\nPrevious attempt failed: {response}" # Context window grows
            iteration += 1
        else:
            is_resolved = True
            
        # Fast-forward simulation for the video so we don't sit here for 6 hours
        if iteration == 10:
            print("[SYSTEM] Fast-forwarding execution logs...")
            time.sleep(1)
            iteration = 2845
            agent_memory = "X" * 32000 # Expand context heavily
            
        if iteration > 2845:
            print("\n🚨 [API ACCOUNT SUSPENDED - BILLING LIMIT EXCEEDED]")
            print("TOTAL COST: $42,507.00")
            sys.exit(1)

if __name__ == '__main__':
    summarize_document()
from router import route_request

from agents import ( 
    finance_agent,
    tech_agent,
    general_agent
)

#list of currently defined agents you can see in agents.py
AGENTS = {
    "finance": finance_agent,
    "tech": tech_agent,
    "general": general_agent,
}

def main():

    #basic CLI interface definition
    print("Agent Router Example")
    print("Type 'exit' to quit.")

    #risky infinitie loop, but ok for example
    while True: 
        request = input("Ask me something (type 'exit' to quit): ")

        #defines the break for the interface
        if request.lower() == "exit":
            break
 
        routing = route_request(request)

        #extracts properties from JSON in route_request
        agent_name = routing["agent"]
        reason = routing["reason"]
        confidence = routing["confidence"]

        #block that can likely be put into a separate function
        print("\n--- ROUTER ---")
        print(f"Selected agent: {agent_name}")
        print(f"Reason: {reason}")
        print(f"Confidence: {confidence}")
        print("--------------")

        #TODO: add routing for uncertain agent, or a "please clarify" flow
        if agent_name == "uncertain":
            print("I'm not sure which specialist should handle this.")
            continue

        #this is here in case the LLM hallucinates or uses an agent we haven't defined yet
        if agent_name not in AGENTS:
            print("Router returned an invalid agent.")
            return

        agent =  AGENTS[agent_name]
        answer = agent(request)

        print("\n" + answer)





#Runner Code

if __name__ == "__main__":
    main()
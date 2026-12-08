
from agents import run_workflow, synthesize_results

def main():
    while True:
        request = input("Ask me something (type 'exit' to quit): ")
        
        #defines the break for the interface
        if request.lower() == "exit":
            break

        routing = run_workflow(request)

        print(synthesize_results(request, routing))

if __name__ == "__main__":
    main()
from blockchain_node import BlockchainNode

if __name__ == "__main__":
    print("🚀 Quantum Blockchain Simulation Starting...\n")

    nodeA = BlockchainNode("NodeA")
    nodeB = BlockchainNode("NodeB")

    
    user_message = input("Enter your transaction message: ")


    nodeA.send_transaction(nodeB, user_message)


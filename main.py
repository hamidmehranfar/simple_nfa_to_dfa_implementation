class Graph:
    def __init__(self, size):
        self.nodes = [[] for _ in range(size)]

    def addEdge(self, startNode, weight, endNode):
        self.nodes[startNode].append((endNode, weight))


def createGraph():
    nodes, edges = input().split()
    states = input()
    edgesInput = []

    for edge in range(int(edges)):
        edgesInput.append(input())

    for index in range(len(states)):
        if states[index] == "1":
            final_states.append(index)

    machine = Graph(size=int(nodes))

    for transition in edgesInput:
        startNode, endNode, weight = transition.split()
        machine.addEdge(startNode=int(startNode), endNode=int(endNode), weight=weight)

    return machine


def epsilon_closure(state):
    closure = set(state)
    stack = list(state)

    while stack:
        current_state = stack.pop()
        for node in machine.nodes[current_state]:
            if node[1] == '#':
                if node[0] not in closure:
                    stack.append(node[0])
                    closure.add(node[0])
    return closure


def move(states, symbol):
    reachable_states = set()
    for state in states:
        for node in machine.nodes[state]:
            if node[1] == symbol:
                reachable_states.add(node[0])
    return reachable_states


def label_maker(labels):
    sum = 0
    for label in labels:
        sum += pow(2, label)
    return sum


def get_symbols(T):
    symbols = set()
    for node in T:
        for edge in machine.nodes[node]:
            if edge[1] != '#':
                symbols.add(edge[1])

    return symbols


def get_label_when_is_final(finalStates, state):
    if state in finalStates:
        return f"[{state}]"
    return state


def nfa_to_dfa():
    dtran = {}
    dstates = []
    marked = []

    queue = []

    initial_dfa_state = epsilon_closure({0})
    dstates.append((initial_dfa_state, label_maker(initial_dfa_state)))
    queue.append(list(initial_dfa_state))

    while len(queue) != 0:
        T = queue.pop()
        labelT = label_maker(T)
        marked.append(labelT)

        for symbol in get_symbols(T):
            U = epsilon_closure(move(T, symbol))

            labelU = label_maker(U)
            if labelU not in marked:
                dstates.append((U, labelU))
                queue.insert(0, U)

            dtran[(labelT, symbol)] = labelU

    dfa_final_states = set()
    for states in dstates:
        for state in states[0]:
            if state in final_states:
                dfa_final_states.add(states[1])

    sorted_dtran = dict(sorted(dtran.items(), key=lambda item: (item[0][0], item[1], item[0][1])))

    print(len(dtran))
    for start, end in sorted_dtran.items():
        print(f"{get_label_when_is_final(finalStates=dfa_final_states, state=start[0])} "
              f"{get_label_when_is_final(finalStates=dfa_final_states, state=end)} {start[1]}")


machine = None
final_states = []

if __name__ == '__main__':
    machine = createGraph()
    nfa_to_dfa()

"""
Agentic Search Algorithms Implementation
-----------------------------------------
This file contains modular Python implementations of core Agentic Search patterns:
1. ReAct (Reason + Act) Search Loop
2. Dynamic Multi-Hop Agentic RAG Search
3. Tree of Thoughts (ToT) / Best-First Search over Action States
4. Monte Carlo Tree Search (MCTS) for Agent Reasoning
"""

import math
from typing import List, Dict, Any, Optional, Tuple, Callable


# ==========================================
# 1. ReAct (Reason + Act) Search Algorithm
# ==========================================
class ReActAgent:
    """
    Interleaves Thought (Reasoning), Action (Tool execution), and Observation (Tool output).
    Continues searching until a final answer or termination condition is reached.
    """
    def __init__(self, tools: Dict[str, Callable], max_steps: int = 5):
        self.tools = tools
        self.max_steps = max_steps

    def search(self, query: str, llm_fn: Callable) -> str:
        history = [f"User Goal: {query}"]
        
        for step in range(self.max_steps):
            prompt = "\n".join(history) + "\nFormulate Thought and Action [Tool(arg)] or Final Answer:"
            response = llm_fn(prompt)
            history.append(f"Thought/Action: {response}")
            
            if "Final Answer:" in response:
                return response.split("Final Answer:")[-1].strip()
            
            # Simple parsing mock for Action: ToolName(arg)
            action, arg = self._parse_action(response)
            if action in self.tools:
                obs = self.tools[action](arg)
                history.append(f"Observation: {obs}")
            else:
                history.append(f"Observation: Tool '{action}' not found.")
                
        return "Search exceeded maximum steps without reaching a conclusive answer."

    def _parse_action(self, response: str) -> Tuple[str, str]:
        if "Action:" in response:
            line = response.split("Action:")[ -1 ].strip().split("\n")[0]
            if "(" in line and ")" in line:
                tool_name = line.split("(")[0].strip()
                arg = line.split("(")[1].rstrip(")").strip("'\"")
                return tool_name, arg
        return "none", ""


# ==========================================
# 2. Dynamic Multi-Hop Agentic RAG Search
# ==========================================
class DynamicMultiHopRAG:
    """
    Decomposes complex queries into sub-queries, executes vector/keyword searches,
    evaluates answer completeness, and iterates until sufficient information is collected.
    """
    def __init__(self, retriever_fn: Callable, evaluator_fn: Callable, max_hops: int = 3):
        self.retriever = retriever_fn
        self.evaluator = evaluator_fn
        self.max_hops = max_hops

    def execute_search(self, complex_query: str) -> Dict[str, Any]:
        retrieved_context = []
        pending_subqueries = [complex_query]
        
        for hop in range(self.max_hops):
            if not pending_subqueries:
                break
                
            current_subquery = pending_subqueries.pop(0)
            docs = self.retriever(current_subquery)
            retrieved_context.extend(docs)
            
            # Evaluate relevance and remaining gaps
            evaluation = self.evaluator(complex_query, retrieved_context)
            
            if evaluation["is_complete"]:
                return {
                    "status": "complete",
                    "hops": hop + 1,
                    "context": retrieved_context,
                    "answer": evaluation["answer"]
                }
            else:
                # Add newly generated follow-up query
                if evaluation.get("next_subquery"):
                    pending_subqueries.append(evaluation["next_subquery"])

        return {
            "status": "partial",
            "hops": self.max_hops,
            "context": retrieved_context,
            "answer": "Maximum search depth reached with partial context."
        }


# ==========================================
# 3. Tree of Thoughts (ToT) / Best-First Search
# ==========================================
class StateNode:
    def __init__(self, state: str, score: float = 0.0, parent: Optional['StateNode'] = None):
        self.state = state
        self.score = score
        self.parent = parent
        self.children: List['StateNode'] = []

class TreeOfThoughtsSearch:
    """
    Explores multiple reasoning paths simultaneously, scoring states
    and expanding the most promising path (Best-First Search / Beam Search).
    """
    def __init__(self, generator_fn: Callable, evaluator_fn: Callable, beam_width: int = 3, max_depth: int = 4):
        self.generator = generator_fn
        self.evaluator = evaluator_fn
        self.beam_width = beam_width
        self.max_depth = max_depth

    def search(self, initial_prompt: str) -> Optional[StateNode]:
        root = StateNode(state=initial_prompt, score=1.0)
        current_beam = [root]

        for depth in range(self.max_depth):
            candidate_children = []
            
            for node in current_beam:
                # Generate next candidate thoughts/actions
                next_thoughts = self.generator(node.state, num_samples=3)
                for thought in next_thoughts:
                    full_state = f"{node.state}\n-> {thought}"
                    score = self.evaluator(full_state)
                    child = StateNode(state=full_state, score=score, parent=node)
                    node.children.append(child)
                    candidate_children.append(child)

            if not candidate_children:
                break

            # Keep top-k (beam width) candidates based on evaluation score
            candidate_children.sort(key=lambda x: x.score, reverse=True)
            current_beam = candidate_children[:self.beam_width]

            # Return early if top candidate meets success threshold
            if current_beam[0].score >= 0.95:
                return current_beam[0]

        return current_beam[0] if current_beam else None


# ==========================================
# 4. Monte Carlo Tree Search (MCTS) for Agentic Search
# ==========================================
class MCTSNode:
    def __init__(self, state: str, parent: Optional['MCTSNode'] = None):
        self.state = state
        self.parent = parent
        self.children: List['MCTSNode'] = []
        self.visits = 0
        self.value = 0.0

    def is_fully_expanded(self, max_actions: int = 3) -> bool:
        return len(self.children) >= max_actions

    def uct_score(self, exploration_weight: float = 1.414) -> float:
        if self.visits == 0:
            return float('inf')
        parent_visits = self.parent.visits if self.parent else 1
        return (self.value / self.visits) + exploration_weight * math.sqrt(math.log(parent_visits) / self.visits)

class MCTSAnswerSearch:
    def __init__(self, expand_fn: Callable, rollout_eval_fn: Callable):
        self.expand_fn = expand_fn
        self.rollout_eval_fn = rollout_eval_fn

    def search(self, root_state: str, iterations: int = 10) -> str:
        root = MCTSNode(state=root_state)

        for _ in range(iterations):
            # 1. Selection
            node = root
            while node.children and node.is_fully_expanded():
                node = max(node.children, key=lambda c: c.uct_score())

            # 2. Expansion
            if not node.is_fully_expanded():
                new_state = self.expand_fn(node.state, len(node.children))
                child = MCTSNode(state=new_state, parent=node)
                node.children.append(child)
                node = child

            # 3. Simulation / Evaluation
            score = self.rollout_eval_fn(node.state)

            # 4. Backpropagation
            curr = node
            while curr is not None:
                curr.visits += 1
                curr.value += score
                curr = curr.parent

        # Select best child of root
        best_child = max(root.children, key=lambda c: c.visits)
        return best_child.state

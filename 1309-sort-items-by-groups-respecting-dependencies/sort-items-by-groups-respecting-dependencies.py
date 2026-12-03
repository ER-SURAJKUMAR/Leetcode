from collections import defaultdict, deque
from typing import List


class Solution:
    def sortItems(
        self, n: int, m: int, group: List[int], beforeItems: List[List[int]]
    ) -> List[int]:
        next_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        item_graph: List[List[int]] = [[] for _ in range(n)]
        item_indegree = [0] * n

        group_graph: List[set[int]] = [set() for _ in range(total_groups)]
        group_indegree = [0] * total_groups

        for curr in range(n):
            curr_group = group[curr]
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1

                prev_group = group[prev]
                if prev_group != curr_group and curr_group not in group_graph[prev_group]:
                    group_graph[prev_group].add(curr_group)
                    group_indegree[curr_group] += 1

        def topo_sort(adj, indegree, count: int) -> List[int]:
            queue = deque(i for i in range(count) if indegree[i] == 0)
            order: List[int] = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for nxt in adj[node]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == count else []

        sorted_items = topo_sort(item_graph, item_indegree, n)
        if not sorted_items:
            return []

        sorted_groups = topo_sort(group_graph, group_indegree, total_groups)
        if not sorted_groups:
            return []

        items_by_group: defaultdict[int, List[int]] = defaultdict(list)
        for item in sorted_items:
            items_by_group[group[item]].append(item)

        result: List[int] = []
        for grp in sorted_groups:
            result.extend(items_by_group[grp])

        return result
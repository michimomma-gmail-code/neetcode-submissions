class UnionFind:
    def __init__(self, n):
        self.size = [1] * n
        self.parent = [i for i in range(n)]

    def find(self, node):
        while self.parent[node] != node:
            self.parent[node] = self.parent[self.parent[node]]
            node = self.parent[node]
        return self.parent[node]

    def union(self, n1, n2):
        p1, p2 = self.find(n1), self.find(n2)
        if p1 == p2:
            return False

        if self.size[p1] > self.size[p2]:
            self.parent[p2] = p1
            self.size[p1] += self.size[p2]
        else:
            self.parent[p1] = p2
            self.size[p2] += self.size[p1]

        return True

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        
        # email to email_id
        email_id = {}
        email_id_list = []
        email_name = {}

        for account in accounts:
            name, email = account[0], account[1:]
            for em in email:
                if em not in email_id:
                    email_id[em] = len(email_id_list)
                    email_id_list.append(em)
                    email_name[em] = name

        num_email = len(email_id_list)
        uf = UnionFind(num_email)

        for account in accounts:
            if len(account) >= 3:
                e1 = account[1]
                ek = account[2:]
                for e in ek:
                    uf.union(email_id[e1], email_id[e])

        group = defaultdict(set)
        for account in accounts:
            ek = None
            name, e1 = account[0], account[1]
            group[uf.find(email_id[e1])].add(e1)
            if len(account) >= 3:
                group[uf.find(email_id[e1])].update(account[2:])
            
        print(group)
        res = []
        for i, gr in group.items():
            name = email_name[email_id_list[i]]
            res.append([name, *(sorted(gr))])

        return res

            


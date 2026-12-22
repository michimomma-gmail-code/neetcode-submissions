class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        
        email_name = {}
        for acc in accounts:
            name, email = acc[0], acc[1:]
            for em in email:
                email_name[em] = name

        parent = {email: email for email in email_name.keys()}
        size = {email: 1 for email in email_name.keys()}
        
        def find(m1):
            while parent[m1] != m1:
                parent[m1] = parent[parent[m1]]
                m1 = parent[m1]

            return parent[m1]

        def union(m1, m2):
            p1, p2 = find(m1), find(m2)

            if p1 == p2:
                return False

            if size[p1] > size[p2]:
                size[p1] += size[p2]
                parent[p2] = parent[p1]
            else:
                size[p2] += size[p1]
                parent[p1] = parent[p2]

            return True

        for acc in accounts:
            name = acc[0]
            email = acc[1:]
            m1 = email[0]
            for m2 in email[1:]:
                union(m1, m2)

        parent_set = defaultdict(list)

        for em in parent:
            parent_set[find(em)].append(em)

        res = []
        for par in parent_set:
            res.append([ email_name[par], *sorted(parent_set[par])])

        return res


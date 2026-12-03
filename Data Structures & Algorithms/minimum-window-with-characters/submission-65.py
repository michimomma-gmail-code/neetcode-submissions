class Solution:
    def minWindow0(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        t_freq = {}
        for c in t:
            t_freq[c] = 1 + t_freq.get(c, 0)

        min_length = len(s)
        
        res = ""
        for r in range(len(s)):

            if s[r] in t_freq and t_freq[s[r]] > 0:
                decreased = {}

                if len(t) == 1:
                    return t

                t_freq[s[r]] -= 1
                decreased[s[r]] = 1
                l = r -1
                
                min_l = l
                num_match = 0


                while l < r and l >=0:
                    if s[l] in t_freq and t_freq[s[l]] > 0:
                        t_freq[s[l]] -= 1
                        decreased[s[l]] = 1 + decreased.get(s[l], 0)
                        min_l = min(min_l, l)
                        num_match += 1
                    l -= 1
                
#                print(f'num_match = {num_match}')
#                print(min_l)

                if num_match == len(t)-1 and min_length >= r-min_l+1:
                    s_sub = s[min_l:r+1]
                    min_length = r-min_l+1
#                    print(f'min_length = {min_length}')
#                    print(s_sub)
                    res = s_sub

                for x in decreased:
                    t_freq[x] += decreased[x]

        return res

    def minWindow(self, s: str, t: str) -> str:

        if t == "":
            return ""

        t_freq, window = {}, {}

        for c in t:
            t_freq[c] = 1 + t_freq.get(c, 0)

        min_length = float("infinity")
        res = [-1, -1]
        
        have, need = 0, len(t_freq)
        
        l = 0
        for r in range(len(s)):
            c = s[r]
            window[c] = 1 + window.get(c, 0)

            if c in t_freq and window[c] == t_freq[c]:
                have += 1
            
            while have == need:
                if r - l + 1 < min_length:
                    res = [l, r]
                    min_length = r - l + 1
                # move l (l -> l+1)
                window[s[l]] -= 1
                if s[l] in t_freq and window[s[l]] < t_freq[s[l]]:
                    have -= 1
                l += 1
        l, r = res
#        print(res)
        return s[l:r+1] if min_length != float("infinity") else ""

    def minWindow(self, s: str, t: str) -> str:
        # s = "OUZODYXAZV", t = "XYZ"
        # r: increment one by one
        # l: increment, but if find elem in t (s[r]), stop
        #    if s[r] in set(t):
        #       increment until s[l] = s[r], l += 1
        # if all elements in t is in window, update min_len
        #     need to know if all elements in t is in window
        #
        # 1. last_seen index. need to know min index >= l
        # 2. seen set. easy to check: len(t_s) = len(seen)
        #    need state menagement. remove s[l] if find s[l] = s[r]
        #
        t_s = set(t)

        seen = set()
        for _t in t:
            if not _t in s:
                return ""

        seen = set()
        l = 0
        min_str = s

        for r in range(len(s)):
            if s[r] in seen:
                while l < r and s[l] in seen:
                    l += 1
                seen.remove(s[r])
            
            if s[r] in t_s:
                seen.add(s[r])

            while l < r and s[l] not in seen:
                l += 1

            if len(seen) == len(t_s):
                if len(min_str) > (r - l + 1):
                    min_str = s[l : (r + 1)]

        return min_str





    def minWindow(self, s: str, t: str) -> str:

        freq_t = Counter(t)
        print(freq_t, len(freq_t))

        freq_s = {}
        left = 0
        done = 0
        min_len = len(s)
        res = s

        for right in range(len(s)):
            if s[right] not in freq_t:
                continue
            
            freq_s[s[right]] = 1 + freq_s.get(s[right], 0)
            if freq_s[s[right]] == freq_t[s[right]]:
                done += 1

            if done < len(freq_t):
                continue

#            print("done", freq_t, freq_s)
            # # clean up
            while (s[left] not in freq_t) or (freq_s[s[left]] > freq_t[s[left]]):
                if s[left] in freq_s:
                    freq_s[s[left]] -= 1
                left += 1
#                print("left = ", left, "right = ", right)
            if min_len > (right - left + 1):
                min_len = right - left + 1
                res = s[left:(right+1)]

        if done == len(freq_t):
            return res
        else:
            return ""



















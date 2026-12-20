class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        output = set()
        accepted = {}
        for r, i in enumerate(emails):
            local, ___, domain = i.partition("@")
            local = local.split("+")[0]
            local = local.replace(".", "")
            output.add(local + "@" + domain)
            # adds = domain.count('.')

            # if adds > 1:
            #     continue

            # domain = domain.split(".")[0]
            # if len(local) > 0 and len(domain) > 0:
            #     tot = local + "@" + domain
            #     print(f"original: {i}, {tot}")
            #     output.add(tot)

            #     accept = f"{r}-{i}"
            #     accepted[accept] = 1
        print(accepted)
        return len(output)
            # char = 0
            # counts = {}
            # for l in i:
            #     if l in counts:
            #         counts[l] += 1
            #     else:
            #         counts[l] = 0
                
            # print(counts)
            
        #     if counts["@"] == 1 and counts["+"] > 0:
        #         local, ___, domain = i.partition("@")
        #         if len(local) > 0 and len(domain) > 0:
        #         # print(f"{r}: {local}")
        #         # print(f"{r}: {domain}")
        #             if local[0] != "+":
        #                 if domain.count(".") == 1:
        #                     print(f"Accepted: {i} ")
        #                     output += 1
        #                 # if domain.endswith(".com") and len(domain) > 4 and domain.count(".") == 1:
        #                 #     output += 1
        #                 #     print(f"Accepted: {i} ")
            
        # return output
                
            
            # before = True

            

        
            # for k ,j in enumerate(i):
            #     if k == 0 and j == "+":
            #         print("Local name starts with +")
            #         break
            #     elif j == "@":
            #         if char > 1:
            #             print(f"@ > 1 at {k}")
            #             break
            #         else:
            #             print(f"j == @ at {k}")
            #             before = False:
            #             char += 1
            #     elif j == "+" and before == False:
            #         print("domain can't have plus")
            #         break
            

                

        
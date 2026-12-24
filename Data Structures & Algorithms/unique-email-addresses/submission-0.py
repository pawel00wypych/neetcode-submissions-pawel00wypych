class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        unique_emails = set()
        for em in emails:
            tr_em = self.transform_email(em)
            unique_emails.add(tr_em)
        return len(unique_emails)
    
    def transform_email(self, email: str) -> int:
        local_name = ''
        domain = ''
        i = 0
        while i < len(email):
            if email[i] == '@':
                break
            elif email[i] == '.':
                i += 1
                continue
            elif email[i] == '+':
                while email[i] != '@':
                    i += 1
                break
            local_name = ''.join(local_name + email[i])
            i += 1
         
        domain = ''.join(email[i+1:])
        return local_name + '@' + domain
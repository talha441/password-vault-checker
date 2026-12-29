#!/usr/bin/env python3
"""Password Vault Checker — by Abu Talha / Cyber Solution BD. Find weak and reused passwords in a list (offline)."""
def check(passwords):
    weak=[p for p in passwords if len(p)<10 or p.isdigit() or p.isalpha()]
    reused=[p for p in set(passwords) if passwords.count(p)>1]
    return {"total":len(passwords),"weak_count":len(weak),"reused_count":len(reused),"advice":"Use 12+ character unique passwords with a password manager."}
def main():
    import argparse,json;a=argparse.ArgumentParser();a.add_argument("passwords",nargs="+");x=a.parse_args();print(json.dumps(check(x.passwords),indent=2))

if __name__=="__main__":main()

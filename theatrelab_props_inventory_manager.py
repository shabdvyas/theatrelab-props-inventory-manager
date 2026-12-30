"""Props inventory manager."""
class Prop:
    def __init__(self,name,category,value,condition="good",scenes=None):
        self.name,self.category,self.value,self.condition=name,category,value,condition
        self.scenes=scenes or []; self.checked_out_to=None
class Inventory:
    def __init__(self): self.props=[]
    def add(self,prop): self.props.append(prop)
    def search(self,term):
        t=term.lower(); return [p for p in self.props if t in p.name.lower() or t in p.category.lower()]
    def for_scene(self,scene): return [p for p in self.props if scene in p.scenes]
    def checkout(self,name,who):
        for p in self.props:
            if p.name==name: p.checked_out_to=who; return True
        return False
    def replacement_budget(self):
        return sum(p.value for p in self.props if p.condition in ("damaged","missing"))
    def total_value(self): return sum(p.value for p in self.props)
    def summary(self):
        from collections import Counter
        return Counter(p.condition for p in self.props)

if __name__=="__main__":
    inv=Inventory()
    for args in [("Poison vial","hand prop",450,"good",["Tomb"]),
                 ("Rapier","weapon",3200,"good",["Duel"]),
                 ("Lantern","practical",1100,"damaged",["Balcony","Tomb"]),
                 ("Letter","paper",50,"good",["Friar's cell"]),
                 ("Mask","costume prop",700,"missing",["Ball"])]:
        inv.add(Prop(*args))
    inv.checkout("Rapier","Romeo (fight call)")
    print("=== Props Inventory Manager ===")
    print(f"{len(inv.props)} props | total value Rs{inv.total_value():,} | conditions {dict(inv.summary())}")
    print("Tomb scene props:",[p.name for p in inv.for_scene("Tomb")])
    print("Search 'weapon':",[p.name for p in inv.search("weapon")])
    print(f"Replacement budget needed: Rs{inv.replacement_budget():,}")
    print("Checked out:",[(p.name,p.checked_out_to) for p in inv.props if p.checked_out_to])

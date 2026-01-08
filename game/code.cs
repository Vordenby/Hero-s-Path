public class MobTemp
{

    public string id {get; set;}
    public string Name {get; set;}
    public int Level {get; set;}
    public int BaseHP {get; set;}
    public int BaseDmg {get; set;}
    public int BaseDef {get; set;}
    public int ExpRew {get; set;}
    public string Sprite {get; set;}
    public string Description {get; set;}

}

public class ItemTemp
{
    
    public string id {get; set;}
    public string Name {get; set;}
    public string Type {get; set;}
    public string Rarity {get; set;}    public int DmgBonus {get; set;}
    public int HPBonus {get; set;}
    public int DefBouns {get; set;}
    public float ExpBonus {get; set;}
    public string Description {get; set;}
    public string Sprite {get; set;}

}

public class LocationEnemyEntry
{
    
    public string id {get; set;}
    public int Weight {get; set;}

}

public class LocationLootEntry
{
    
    public string id {get; set;}
    public int Weight {get; set;}

}


/^\[Event /{ev=$0;t++}
/^\[WhiteElo /{split($0,a,"\"");w=a[2]+0}
/^\[BlackElo /{split($0,a,"\"");b=a[2]+0}
/^1\. /{ if(ev!~/ullet/ && (w+b)/2>=1500){gsub(/\{[^}]*\}/,"");gsub(/[0-9]+\.+ /,"");gsub(/[!?]/,"");gsub(/ +/," ");k=split($0,m," ");s="";for(i=1;i<=k&&i<=20;i++)s=s m[i] " ";print int((w+b)/2) "\t-\t" s; if(++n>=700000)exit}}

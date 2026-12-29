/^\[Event /{ev=$0}
/^\[WhiteElo /{split($0,a,"\"");w=a[2]+0}
/^\[BlackElo /{split($0,a,"\"");b=a[2]+0}
/^\[Result /{split($0,a,"\"");r=a[2]}
/^1\. /{ if(ev!~/ullet/ && r!="*"){e=(w+b)/2;gsub(/\{[^}]*\}/,"");gsub(/[0-9]+\.+ /,"");gsub(/[!?]/,"");gsub(/ +/," ");k=split($0,m," ");s="";for(i=1;i<k&&i<=22;i++)s=s m[i] " ";print int(e) "\t" (r=="1-0"?"w":r=="0-1"?"b":"d") "\t" s; if(++n>=2600000)exit}}

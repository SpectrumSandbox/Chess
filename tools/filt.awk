/^\[Event /{ev=$0}
/^\[WhiteElo /{split($0,a,"\"");w=a[2]+0}
/^\[BlackElo /{split($0,a,"\"");b=a[2]+0}
/^\[Result /{split($0,a,"\"");r=a[2]}
/^1\. e4 /{n++; if(ev!~/ullet/ && (w+b)/2>=1400 && ($0~/^1\. e4 [^.]*(1\.\.\. )?c6 /|| $0~/^1\. e4 [^.]*(1\.\.\. )?e5 ([^.]*)2\. Nc3 /)){gsub(/\{[^}]*\}/,"");gsub(/[0-9]+\.+ /,"");gsub(/[!?]/,"");gsub(/ +/," ");k=split($0,m," ");s="";for(i=1;i<=k&&i<=24;i++)s=s m[i] " ";print int((w+b)/2) "\t" r "\t" s}}
/^\[Event /{t++}
END{print t > "/home/claude/trainer/total.txt"}

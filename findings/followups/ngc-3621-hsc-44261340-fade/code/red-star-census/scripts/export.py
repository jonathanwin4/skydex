import sys,csv;out=sys.argv[1];src=open('code/hstat.py').read().split("for lo,hi in")[0];exec(src)
R=[];m=red&(fi>=.8)&(fi<8);sel=np.r_[np.where(m)[0],7141]
for i in sel:
    why=''
    if dm[i]>1 or cons[i]>1: why='artefact' if i in art else ('moved' if mover(i) is not None else '')
    R.append((int(i),'%.6f'%A[i,0],'%.6f'%A[i,1],'%.5f'%fi[i],'%.3f'%fv[i],'%.4f'%l[i],'%.4f'%e[i],int(A[i,6]),'%.3f'%VI[i],int(m[i]),why))
w=csv.writer(open(out+'/census.csv','w'),lineterminator='\n');w.writerow('id ra_deg dec_deg f814w_2003_ujy f555w_2003_ujy f814w_late_ujy f814w_late_err_ujy late_visits v_minus_i_ab in_sample rejected_as'.split());w.writerows(R);print(len(R),'rows')

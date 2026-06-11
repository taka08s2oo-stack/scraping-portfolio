#include <stdio.h>

int main(void) {
    int s, f, salary, worktime, rworktime,i,days;
    double money,total;
    
    total=0;

    printf("時給: ");
    scanf("%d", &salary);
    printf("入力する日数: ");
    scanf("%d", &days);

    for(i=1;i<=days;i++){

    printf("%d日目の勤務開始時刻: ",i);
    scanf("%d", &s);
   
    if (s==-1){
        continue;
    }

    if (s==-2){
        break;
    } 
    
    printf("%d日目の勤務終了時刻: ",i);
    scanf("%d", &f);
   
    worktime = (f / 100 * 60 + f % 100) - (s / 100 * 60 + s % 100);
    money=0;

    if (worktime <= 360) {
        rworktime = worktime;
        money = (double)rworktime * salary / 60;
    } else if (worktime > 360 && worktime <= 480) {
        rworktime = worktime - 45;
        money = (double)rworktime * salary / 60;
    } else if (worktime > 480) {
        rworktime = worktime - 60;
        money = (double)rworktime * salary / 60;
    }
 total += money;
}
    printf("給料: %f\n", total);
    return 0;
}
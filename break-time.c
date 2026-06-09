#include <stdio.h>

int main(void) {
    int s, f, salary, worktime, rworktime;
    double money;
    printf("勤務開始時刻: ");
    scanf("%d", &s);
    printf("勤務終了時刻: ");
    scanf("%d", &f);
    printf("時給: ");
    scanf("%d", &salary);
   
    worktime = (f / 100 * 60 + f % 100) - (s / 100 * 60 + s % 100);
    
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

    printf("給料: %f\n", money);
    return 0;
}
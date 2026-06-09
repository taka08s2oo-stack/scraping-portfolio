#include<stdio.h>
#include<stdlib.h>
#include<time.h>
int main(void){
    int r,n,i;

    srand(time(NULL));
    r=rand()%100+1;

    for(i=1;i<=10;i++){
    
    printf("ヒント数を入力してください：　");
    scanf("%d",&n);

    if (r>n)
        printf("もっと大きい！\n");
    else if(r<n)
        printf("もっと小さい！\n");
    else{
        printf("正解！%d回で当てました！",i);
        break;
    }
}

    switch(i){
      case(11):
      printf("げーむおーばー") ;
      break;
      default:
      printf("また会おうね");
}
return 0;
}
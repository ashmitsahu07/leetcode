#include <stdio.h>
int main()
{
  int a[]={10,30,20,60};
  int i,n;
  printf("Enter the number to find");
  scanf("%d",&n);
  int size=sizeof(a)/sizeof(a[0]);
  for(i=0;i<size-1;i++)
  {
    int sum=a[i]+a[i+1];
    if(sum==n)
    {
      printf("Index are:[%d %d]",i,(i+1)); 
    }
    sum=0;
  }
  
  return 0;
}
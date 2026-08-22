
import java.util.Scanner;


public class Crud_Array {

    
    public static void main(String[] args) {
        int num[] = new int[10];
        int op, i, j, n=0;
        Scanner cin=new Scanner(System.in);
        do{
            System.out.println("1. Input:");
            System.out.println("2. Output:");
            System.out.println("3. Search:");
            System.out.println("4. Update:");
            System.out.println("5. Delete:");
            System.out.println("6. Sort:");
            System.out.println("7. Exit....:");
            System.out.print("Please choose option:");
            op=cin.nextInt();
            switch(op){
                case 1:{
                    System.out.print("Enter N:");
                    n=cin.nextInt();
                    for( i=0; i<n; i++){
                        System.out.println("Enter Number:");
                        num[i]=cin.nextInt();
                    }
                }break;
                case 2:{
                    for(i=0; i<n; i++){
                        System.out.println("Number="+num[i]);
                    }
                }break;
                case 3:{
                    int search_num;
                    boolean check =false;
                    System.out.println("Enter number of search:");
                    search_num=cin.nextInt();
                    for(i=0; i<n; i++){
                        if (search_num == num[i]){
                            System.out.println("Number:"+num[i]);
                            System.out.println("Search Found");
                            check=true;
                        }
                    }
                    if(check==false){
                        System.out.println("Search Not Found!!");
                    }
                }break;
                case 4:{
                    int update_num;
                    boolean check = false;
                    System.out.println("Enter Number to Update:");
                    update_num=cin.nextInt();
                    for(i=0; i<n; i++){
                        if (update_num == num[i]){
                            System.out.println("Enter new Number :");
                            num[i]=cin.nextInt();
                            check = true;
                        }
                    }
                    if (check==false){
                        System.out.println("Update Not success!");
                    }
                    else{
                        System.out.println("Update success");
                    }
                }break;
                case 5:{
                    int delete_num;
                    boolean check=false;
                    System.out.println("Enter Number to delete:");
                    delete_num=cin.nextInt();
                    for(i=0; i<n; i++){
                        if (delete_num == num[i]){
                            for(j=i; j<n; j++){
                                num[j]=num[j+1];
                            }
                            n--;
                        }
                    }
                    if(check=false){
                        System.out.println("Delete not success!!");
                    }
                    else{
                        System.out.println("Delete success");
                    }
                }
            }
        }while(op !=0);
    }
    
}

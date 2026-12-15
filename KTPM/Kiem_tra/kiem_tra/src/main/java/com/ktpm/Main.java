package com.ktpm;

public class Main {
    public static void main(String[] args) {
        System.out.println("Hello world!");
    }

    public static int gcd(int a, int b){
        if (a == 0 || b == 0){
            return a + b;
        }
        while (a != b){
            if (a > b){
                a -= b; // a = a - b
            }else{
                b -= a;
            }
        }
        return a;
    }

}
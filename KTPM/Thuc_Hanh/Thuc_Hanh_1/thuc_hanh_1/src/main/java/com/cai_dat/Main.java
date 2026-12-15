package com.cai_dat;

public class Main {
    public static void main(String[] args) {
        System.out.println("Hello world!");
    }
    
    public static int findFirstDivisibleBy5(int[] a) {
        if (a == null || a.length == 0) {
            return -1;
        }

        for (int i = 0; i < a.length; i++) {
            if (a[i] > 0 && a[i] % 5 == 0) {
                return a[i];
            }
        }

        return -1;
    }

    public static int findSecondLargest(int[] a) {
        if (a == null || a.length < 2) {
            return Integer.MIN_VALUE;
        }

        int max = Integer.MIN_VALUE;
        int second = Integer.MIN_VALUE;

        for (int i = 0; i < a.length; i++) {
            if (a[i] > max) {
                second = max;
                max = a[i];
            } else if (a[i] > second && a[i] < max) {
                second = a[i];
            }
        }

        return second;
    }
}
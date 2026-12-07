#include <iostream>
#include <string>
#include <stdexcept>
#include <windows.h>

using namespace std;

int main() {
    SetConsoleCP(CP_UTF8);
    SetConsoleOutputCP(CP_UTF8);
    try {
        string text;
        cout << "Введите текст: ";
        //обработка ошибок
        if (!getline(cin, text))
            throw runtime_error("Ошибка ввода!");
        if (text.empty())
            throw runtime_error("Пустая строка!");
        //объявление массива алфавита
            string letters[][2] = {
            {"a","A"},{"b","B"},{"c","C"},{"d","D"},
            {"e","E"},{"f","F"},{"g","G"},{"h","H"},
            {"i","I"},{"j","J"},{"k","K"},{"l","L"},
            {"m","M"},{"n","N"},{"o","O"},{"p","P"},
            {"q","Q"},{"r","R"},{"s","S"},{"t","T"},
            {"u","U"},{"v","V"},{"w","W"},{"x","X"},
            {"y","Y"},{"z","Z"},
            {"а","А"},{"б","Б"},{"в","В"},{"г","Г"},
            {"д","Д"},{"е","Е"},{"ё","Ё"},{"ж","Ж"},
            {"з","З"},{"и","И"},{"й","Й"},{"к","К"},
            {"л","Л"},{"м","М"},{"н","Н"},{"о","О"},
            {"п","П"},{"р","Р"},{"с","С"},{"т","Т"},
            {"у","У"},{"ф","Ф"},{"х","Х"},{"ц","Ц"},
            {"ч","Ч"},{"ш","Ш"},{"щ","Щ"},{"ъ","Ъ"},
            {"ы","Ы"},{"ь","Ь"},{"э","Э"},{"ю","Ю"},
            {"я","Я"}
        };
        bool found = false;
        for (int i = 0; i < (int)size(letters); i++) { //просматриваем массив букв
            int count = 0;
            for (int j = 0; j < (int)text.size(); j++) { //просматриваем текст пользователя
                string ch = text.substr(j, letters[i][0].size());
                if (ch == letters[i][0] || ch == letters[i][1])  //проверка на совпадение с буквой
                    count++;
            }
            //вывод результата
            if (count > 0) {
                cout << letters[i][0] << ": " << count << endl;
                found = true;
            }
        }
        if (!found) //букв в тексте нет
            throw runtime_error("В тексте нет букв!");
    } catch (const exception& e) { //обработка стандартных исключений
        cout << "Ошибка: " << e.what() << endl; //вывод сообщения об ошибке
        return 1;
    }
    }
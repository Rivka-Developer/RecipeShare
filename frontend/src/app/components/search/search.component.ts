// import { Component } from '@angular/core';
// import { CommonModule } from '@angular/common';
// import { FormsModule } from '@angular/forms';
// import { RouterModule } from '@angular/router';
// import { ApiService } from '../../services/api.service';

// @Component({
//   selector: 'app-search',
//   standalone: true,
//   imports: [CommonModule, FormsModule, RouterModule],
//   templateUrl: './search.component.html'
// })
// export class SearchComponent {
//   userIngs: string[] = [];
//   results: any[] = [];
//   hasSearched = false;  // ✅ דגל חדש - האם המשתמש כבר חיפש?

//   constructor(private api: ApiService) {}

//   add(ing: string) {
//     if (ing && ing.trim() && !this.userIngs.includes(ing.trim().toLowerCase())) {
//       this.userIngs.push(ing.trim().toLowerCase());
//     }
//   }

//   remove(ing: string) {
//     this.userIngs = this.userIngs.filter(i => i !== ing);
//     // ✅ אם הסירו את כל הרכיבים, נאפס את התוצאות
//     if (this.userIngs.length === 0) {
//       this.results = [];
//       this.hasSearched = false;
//     }
//   }

//   search() {
//     if (this.userIngs.length === 0) {
//       return;
//     }
    
//     this.hasSearched = true;  // ✅ סימון שהמשתמש חיפש
    
//     this.api.search(this.userIngs).subscribe({
//       next: (res) => {
//         this.results = res.results || [];
//       },
//       error: (err) => {
//         console.error('שגיאה בחיפוש:', err);
//         alert('שגיאה בחיפוש מתכונים');
//         this.results = [];
//       }
//     });
//   }
// }
import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { RouterModule } from '@angular/router';
import { ApiService } from '../../services/api.service';

@Component({
  selector: 'app-search',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterModule],
  templateUrl: './search.component.html'
})
export class SearchComponent {
  userIngs: string[] = [];
  results: any[] = [];
  hasSearched = false;
  summary: any = null;

  constructor(private api: ApiService) {}

  add(ing: string) {
    const trimmed = ing.trim().toLowerCase();
    if (trimmed && !this.userIngs.includes(trimmed)) {
      this.userIngs.push(trimmed);
    }
  }

  remove(ing: string) {
    this.userIngs = this.userIngs.filter(i => i !== ing);
    if (this.userIngs.length === 0) {
      this.results = [];
      this.hasSearched = false;
      this.summary = null;
    }
  }

  search() {
    if (this.userIngs.length === 0) return;
    
    this.hasSearched = true;
    this.api.search(this.userIngs).subscribe({
      next: (res: any) => {
        // קבלת רשימת התוצאות והסיכום כפי שהוגדרו בשרת
        this.results = res.results;
        this.summary = res.summary;
      },
      error: (err) => {
        console.error('שגיאה בחיפוש:', err);
        this.results = [];
      }
    });
  }
}
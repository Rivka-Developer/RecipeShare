// // import { Component } from '@angular/core';
// // import { CommonModule } from '@angular/common';
// // import { FormsModule } from '@angular/forms';
// // import { ApiService } from '../../services/api.service';

// // @Component({
// //   selector: 'app-personal-area',
// //   standalone: true,
// //   imports: [CommonModule, FormsModule],
// //   templateUrl: './personal-area.component.html'
// // })
// // export class PersonalAreaComponent {
// //   newRecipe = { title: '', instructions: '', type: 'Parve' };
// //   ingredients: any[] = [];
// //   selectedFile: File | null = null;

// //   constructor(public api: ApiService) {}

// //  addIng(product: string, amount: any, unit: string) {
// //   if (product && amount && unit) {
// //     // חשוב להפוך את הכמות למספר כבר כאן
// //     this.ingredients.push({ 
// //       product: product, 
// //       amount: parseFloat(amount), 
// //       unit: unit 
// //     });
// //   } else {
// //     alert("חובה למלא את כל שדות הרכיב");
// //   }
// // }

// //   onFileSelected(event: any) {
// //     this.selectedFile = event.target.files[0];
// //   }

// //   requestRole() {
// //     this.api.requestUploader().subscribe(res => alert(res.message));
// //   }

// //   save() {
// //     const data = { ...this.newRecipe, ingredients: this.ingredients };
// //     this.api.addRecipe(data).subscribe({
// //       next: (res: any) => {
// //         if (this.selectedFile) {
// //           this.api.uploadImage(res.recipe_id, this.selectedFile).subscribe(() => {
// //             alert('המתכון והתמונות נשמרו בהצלחה!');
// //             this.resetForm();
// //           });
// //         } else {
// //           alert('המתכון נשמר (ללא תמונה)');
// //           this.resetForm();
// //         }
// //       },
// //       error: (err) => alert(err.error.message)
// //     });
// //   }

// //   resetForm() {
// //     this.newRecipe = { title: '', instructions: '', type: 'Parve' };
// //     this.ingredients = [];
// //     this.selectedFile = null;
// //   }
// // }
// import { Component } from '@angular/core';
// import { CommonModule } from '@angular/common';
// import { FormsModule } from '@angular/forms';
// import { ApiService } from '../../services/api.service';

// @Component({
//   selector: 'app-personal-area',
//   standalone: true,
//   imports: [CommonModule, FormsModule],
//   templateUrl: './personal-area.component.html'
// })
// export class PersonalAreaComponent {
//   newRecipe = { title: '', instructions: '', type: 'Parve' };
//   ingredients: any[] = [];
//   selectedFile: File | null = null;

//   constructor(public api: ApiService) {}

//   addIng(product: string, amount: any, unit: string) {
//     // ✅ בדיקה מחמירה יותר
//     if (!product || !product.trim()) {
//       alert("חובה להזין שם מוצר");
//       return;
//     }
    
//     if (!unit || !unit.trim()) {
//       alert("חובה להזין יחידה");
//       return;
//     }
    
//     // ✅ המרה לmספר ובדיקה שזה מספר תקין
//     const numAmount = parseFloat(amount);
    
//     if (isNaN(numAmount) || numAmount <= 0) {
//       alert("חובה להזין כמות תקינה (מספר חיובי)");
//       return;
//     }
    
//     // ✅ הוספה עם הערכים התקינים
//     this.ingredients.push({ 
//       product: product.trim(), 
//       amount: numAmount,  // מספר תקין
//       unit: unit.trim() 
//     });
//   }

//   onFileSelected(event: any) {
//     this.selectedFile = event.target.files[0];
//   }

//   requestRole() {
//     this.api.requestUploader().subscribe({
//       next: (res) => alert(res.message),
//       error: (err) => alert(err.error?.message || 'שגיאה בשליחת הבקשה')
//     });
//   }

//   save() {
//     // ✅ בדיקות לפני שליחה
//     if (!this.newRecipe.title || !this.newRecipe.title.trim()) {
//       alert('חובה למלא שם מתכון');
//       return;
//     }
    
//     if (!this.newRecipe.instructions || !this.newRecipe.instructions.trim()) {
//       alert('חובה למלא הוראות הכנה');
//       return;
//     }
    
//     if (this.ingredients.length === 0) {
//       alert('חובה להוסיף לפחות מרכיב אחד');
//       return;
//     }
    
//     // ✅ הכנת הנתונים לשליחה
//     const data = { 
//       title: this.newRecipe.title.trim(),
//       instructions: this.newRecipe.instructions.trim(),
//       type: this.newRecipe.type,
//       ingredients: this.ingredients 
//     };
    
//     console.log('שולח נתונים:', JSON.stringify(data, null, 2));  // ✅ לבדיקה
    
//     this.api.addRecipe(data).subscribe({
//       next: (res: any) => {
//         console.log('המתכון נשמר:', res);
        
//         if (this.selectedFile) {
//           this.api.uploadImage(res.recipe_id, this.selectedFile).subscribe({
//             next: () => {
//               alert('המתכון והתמונות נשמרו בהצלחה!');
//               this.resetForm();
//             },
//             error: (err) => {
//               console.error('שגיאה בהעלאת תמונה:', err);
//               alert('המתכון נשמר אבל הייתה בעיה בהעלאת התמונה');
//               this.resetForm();
//             }
//           });
//         } else {
//           alert('המתכון נשמר בהצלחה (ללא תמונה)');
//           this.resetForm();
//         }
//       },
//       error: (err) => {
//         console.error('שגיאה בשמירת מתכון:', err);
//         alert(err.error?.message || 'שגיאה בשמירת המתכון');
//       }
//     });
//   }

//   resetForm() {
//     this.newRecipe = { title: '', instructions: '', type: 'Parve' };
//     this.ingredients = [];
//     this.selectedFile = null;
//   }
// }
import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ApiService } from '../../services/api.service';

@Component({
  selector: 'app-personal-area',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './personal-area.component.html'
})
export class PersonalAreaComponent {
  newRecipe = { title: '', instructions: '', type: 'Parve' };
  ingredients: any[] = [];
  selectedFile: File | null = null;

  constructor(public api: ApiService) {}

  // הפונקציה שהייתה חסרה וגרמה לשגיאה
  requestRole() {
    this.api.requestUploader().subscribe({
      next: (res) => alert(res.message),
      error: (err) => alert(err.error?.message || 'שגיאה בשליחת הבקשה')
    });
  }

  addIng(product: string, amount: any, unit: string) {
    const numAmount = parseFloat(amount);
    if (product && numAmount > 0 && unit) {
      this.ingredients.push({ 
        product: product.trim(), 
        amount: numAmount, 
        unit: unit.trim() 
      });
    } else {
      alert("נא למלא שדות רכיב תקינים");
    }
  }

  onFileSelected(event: any) {
    this.selectedFile = event.target.files[0];
  }

  save() {
    if (!this.newRecipe.title || this.ingredients.length === 0) {
      alert('נא למלא שם מתכון ולהוסיף לפחות רכיב אחד');
      return;
    }

    const data = { ...this.newRecipe, ingredients: this.ingredients };
    this.api.addRecipe(data).subscribe({
      next: (res: any) => {
        if (this.selectedFile) {
          this.api.uploadImage(res.recipe_id, this.selectedFile).subscribe({
            next: () => {
              alert('המתכון נשמר בהצלחה!');
              this.resetForm();
            },
            error: () => alert('המתכון נשמר אך התמונה נכשלה')
          });
        } else {
          alert('המתכון נשמר (ללא תמונה)');
          this.resetForm();
        }
      },
      error: (err) => alert(err.error?.message || 'שגיאה בשמירה')
    });
  }

  resetForm() {
    this.newRecipe = { title: '', instructions: '', type: 'Parve' };
    this.ingredients = [];
    this.selectedFile = null;
  }
}
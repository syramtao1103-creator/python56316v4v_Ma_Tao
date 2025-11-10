<template>
	<div :style='{"padding":"10px 20px 20px"}'>
		<el-form
			v-if="showType==1"
			:style='{"border":"0px solid #ddd","padding":"30px","boxShadow":"none","borderRadius":"10px","flexWrap":"wrap","background":"#ffffff","display":"flex"}'
			class="add-update-preview"
			ref="ruleForm"
			:rules="rules"
			:model="ruleForm"
			label-width="150px"
		>
			<el-form-item :style='{"width":"calc(50% - 40px)","margin":"0 0px 20px 0","display":"flex"}' label="Original Password" prop="password">
				<el-input type="password" v-model="ruleForm.password" ></el-input>
			</el-form-item>
			<el-form-item :style='{"width":"calc(50% - 40px)","margin":"0 0px 20px 0","display":"flex"}' label="new password" prop="newpassword">
				<el-input type="password" v-model="ruleForm.newpassword" ></el-input>
			</el-form-item>
			<el-form-item :style='{"width":"calc(50% - 40px)","margin":"0 0px 20px 0","display":"flex"}' label="Confirm Password" prop="repassword">
				<el-input type="password" v-model="ruleForm.repassword" ></el-input>
			</el-form-item>
			<el-form-item :style='{"width":"1005px","padding":"0","flexWrap":"wrap","justifyContent":"center","display":"flex"}'>
				<el-button class="btn3" :style='{"cursor":"pointer","padding":"0 24px","margin":"4px","color":"#FFFFFF","minWidth":"154px","outline":"none","borderRadius":"24px","background":"#0CB906","borderWidth":"0","width":"176px","fontSize":"16px","fontWeight":"bold","height":"47px"}' type="primary" @click="onUpdateHandler">
					<span class="icon iconfont icon-queren15" :style='{"margin":"0 2px","fontSize":"16px","color":"#fff","display":"none","height":"40px"}'></span>
					submit
				</el-button>
			</el-form-item>
		</el-form>
	</div>
</template>
<script>
export default {
	data() {
		return {
			dialogVisible: false,
			ruleForm: {},
			payForm: {},
			user: {},
			rules: {
				password: [
					{
						required: true,
						message: "password can not be empty",
						trigger: "blur"
					}
				],
				newpassword: [
					{
						required: true,
						message: "The new password cannot be empty",
						trigger: "blur"
					}
				],
				repassword: [
					{
						required: true,
						message: "Confirm password can not be empty",
						trigger: "blur"
					}
				]
			},
			rules2: {
				password: [
					{
						required: true,
						message: "payment password can not be empty",
						trigger: "blur"
					}
				],
				newpassword: [
					{
						required: true,
						message: "new payment password can not be empty",
						trigger: "blur"
					}
				],
				repassword: [
					{
						required: true,
						message: "confirm new payment password can not be empty",
						trigger: "blur"
					}
				]
			},
			showType: '1'
		};
	},
	mounted() {
		this.$http({
			url: `${this.$storage.get("sessionTable")}/session`,
			method: "get"
		}).then(({ data }) => {
			if (data && data.code === 0) {
				this.user = data.data;
			} else {
				this.$message.error(data.msg);
			}
		});
	},
	methods: {
		onLogout() {
			this.$storage.remove("Token");
			this.$router.replace({ name: "login" });
		},
		// Change Password
		async onUpdateHandler() {
			this.$refs["ruleForm"].validate(async valid => {
				if (valid) {
					var password = "";
					if (this.user.mima) {
						password = this.user.mima;
					} else if (this.user.password) {
						password = this.user.password;
					}
					if(this.$storage.get("sessionTable")=='users'){
						if (this.ruleForm.password != password) {
							this.$message.error("The original password is incorrect");
							return;
						}
						if (this.ruleForm.newpassword != this.ruleForm.repassword) {
							this.$message.error("两次Password输入不一致");
							return;
						}
						this.user.password = this.ruleForm.newpassword;
						this.user.mima = this.ruleForm.newpassword;
						this.$http({
							url: `${this.$storage.get("sessionTable")}/update`,
							method: "post",
							data: this.user
						}).then(({ data }) => {
							if (data && data.code === 0) {
								this.$message({
									message: "Change Password成功,下次LoginSystem生效",
									type: "success",
									duration: 1500,
									onClose: () => {
									}
								});
							} else {
								this.$message.error(data.msg);
							}
						});
						return false
					}
					if (this.ruleForm.password != password) {
						this.$message.error("The original password is incorrect");
						return;
					}
					if (this.ruleForm.newpassword != this.ruleForm.repassword) {
						this.$message.error("两次Password输入不一致");
						return;
					}
					if (this.ruleForm.newpassword == this.ruleForm.password) {
						this.$message.error("The new password is the same as the original password");
						return;
					}
					this.user.password = this.ruleForm.newpassword;
					this.user.mima = this.ruleForm.newpassword;
					this.$http({
						url: `${this.$storage.get("sessionTable")}/update`,
						method: "post",
						data: this.user
					}).then(({ data }) => {
						if (data && data.code === 0) {
							this.$message({
								message: "Change Password成功,下次LoginSystem生效",
								type: "success",
								duration: 1500,
								onClose: () => {
								}
							});
						} else {
							this.$message.error(data.msg);
						}
					});
				}
			});
		}
	}
};
</script>
<style lang="scss" scoped>
	.el-date-editor.el-input {
		width: auto;
	}
	
	.add-update-preview .el-form-item /deep/ .el-form-item__label {
	  	  padding: 0 10px;
	  	  color: #333333;
	  	  white-space: nowrap;
	  	  font-weight: 500;
	  	  width: 150px;
	  	  font-size: 16px;
	  	  line-height: 64px;
	  	  text-align: left;
	  	  height: 64px;
	  	}
	.add-update-preview .el-form-item /deep/ .el-form-item__content {
		margin-left: auto !important;
		margin: auto !important;
		flex: 1;
		display: flex;
		width: 100%;
		justify-content: flex-start;
		align-items: flex-start;
		flex-wrap: wrap;
	}
	
	.add-update-preview .el-input /deep/ .el-input__inner {
	  	  border-radius: 4px;
	  	  padding: 0 0 0 30px;
	  	  box-shadow: inset 0px 3px 6px 1px rgba(0,0,0,0.16);
	  	  outline: none;
	  	  color: #333;
	  	  background: #fafafa;
	  	  width: 100%;
	  	  font-size: 16px;
	  	  border-color: #DADFE6;
	  	  border-width: 1px;
	  	  border-style: solid;
	  	  height: 64px;
	  	}
	
	.add-update-preview .el-select /deep/ .el-input__inner {
	  	  border-radius: 4px;
	  	  padding: 0 0 0 30px;
	  	  box-shadow: inset 0px 3px 6px 1px rgba(0,0,0,0.16);
	  	  outline: none;
	  	  color: #333;
	  	  background: #fafafa;
	  	  width: 100%;
	  	  font-size: 16px;
	  	  border-color: #DADFE6;
	  	  border-width: 1px;
	  	  border-style: solid;
	  	  height: 64px;
	  	}
	
	.add-update-preview .el-date-editor /deep/ .el-input__inner {
	  	  border-radius: 4px;
	  	  padding: 0 0 0 30px;
	  	  box-shadow: inset 0px 3px 6px 1px rgba(0,0,0,0.16);
	  	  outline: none;
	  	  color: #333;
	  	  background: #fafafa;
	  	  width: 100%;
	  	  font-size: 16px;
	  	  border-color: #DADFE6;
	  	  border-width: 1px;
	  	  border-style: solid;
	  	  height: 64px;
	  	}
	
	.add-update-preview /deep/ .el-upload--picture-card {
		background: transparent;
		border: 0;
		border-radius: 0;
		width: auto;
		height: auto;
		line-height: initial;
		vertical-align: middle;
	}
	
	.add-update-preview /deep/ .el-upload-list .el-upload-list__item {
	  	  border: 1px solid #e8e9eb;
	  	  cursor: pointer;
	  	  border-radius: 4px;
	  	  color: #999;
	  	  background: #fafafa;
	  	  font-weight: 600;
	  	  width: 80px;
	  	  font-size: 30px;
	  	  line-height: 80px;
	  	  text-align: center;
	  	  height: 80px;
	  	}
	
	.add-update-preview /deep/ .el-upload .el-icon-plus {
	  	  border: 1px solid #e8e9eb;
	  	  cursor: pointer;
	  	  border-radius: 4px;
	  	  color: #999;
	  	  background: #fafafa;
	  	  font-weight: 600;
	  	  width: 80px;
	  	  font-size: 30px;
	  	  line-height: 80px;
	  	  text-align: center;
	  	  height: 80px;
	  	}
	
	.add-update-preview .el-textarea /deep/ .el-textarea__inner {
	  	  border-radius: 4px;
	  	  padding: 12px 12px 12px 20px;
	  	  box-shadow: inset 0px 3px 6px 1px rgba(0,0,0,0.16);
	  	  outline: none;
	  	  color: #666;
	  	  background: #fafafa;
	  	  width: 100%;
	  	  font-size: 16px;
	  	  border-color: #e8e9eb;
	  	  border-width: 1px;
	  	  border-style: solid;
	  	  height: auto;
	  	}
	
	.add-update-preview .btn3 {
				cursor: pointer;
				padding: 0 24px;
				margin: 4px;
				color: #FFFFFF;
				font-weight: bold;
				font-size: 16px;
				border-radius: 24px;
				outline: none;
				background: #0CB906;
				width: 176px;
				border-width: 0;
				min-width: 154px;
				height: 47px;
			}
	
	.add-update-preview .btn3:hover {
				opacity: 0.8;
			}
</style>
